"""Controlled deployer for the proposed RBI reporting v1 views.

Default mode performs read-only preflight, asks for an explicit phrase, applies only
CREATE VIEW statements, validates the result, and drops only acknowledged views from
this run if deployment or post-checks fail. MySQL DDL implicitly commits; rollback is
explicit DROP VIEW cleanup, never a transaction rollback.
"""
import argparse
import getpass
import os
import re
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parent
DB_NAME='india_digital_payments_db'
RAW='rbi_payment_indicators_raw'
NUMERIC='vw_rbi_numeric'
MIGRATION=ROOT/'sql/migrations/2026_11_24_001_create_rbi_reporting_layer_v1.sql'
ROLLBACK=ROOT/'sql/rollback/2026_11_24_001_create_rbi_reporting_layer_v1_rollback.sql'
TARGETS=[
 'vw_rbi_lineage_v1','vw_rbi_reporting_profile_v1','vw_rbi_business_profile_v1',
 'vw_rbi_latest_release_v1','vw_rbi_release_observations_v1',
 'vw_rbi_trusted_observations_v1','vw_rbi_unresolved_conflicts_v1',
 'vw_rbi_source_lineage_v1']
EXPECTED_TRUSTED={'FLOW8':8384,'STOCK4':985,'INTERNATIONAL4':1193,'FRAUD_MONTHLY':158}
EXPECTED_UNRESOLVED={'INTERNATIONAL4':(37,74),'FRAUD_MONTHLY':(14,336)}
EXPECTED={'raw_rows':33420,'numeric_rows':33417,'canonical_groups':51,
          'canonical_detail_rows':410,'numeric_mismatches':0,'release_rows':33007,
          'trusted_rows':10720,'unresolved_rows':410,'lineage_rows':33420,
          'source_lineage_rows':33420}

class DeploymentError(RuntimeError): pass

def sql_without_comments(source):
    source=re.sub(r'/\*.*?\*/',' ',source,flags=re.S)
    source=re.sub(r'(?m)^\s*--[^\n]*$',' ',source)
    return source

def split_statements(source):
    statements=[]; start=0; quote=None; i=0
    while i<len(source):
        ch=source[i]
        if quote:
            if ch==chr(92): i+=2; continue
            if ch==quote:
                if i+1<len(source) and source[i+1]==quote: i+=2; continue
                quote=None
        elif ch in ("'",'"','`'):
            quote=ch
        elif ch==';':
            part=source[start:i].strip()
            if part: statements.append(part)
            start=i+1
        i+=1
    tail=source[start:].strip()
    if tail: statements.append(tail)
    if quote: raise DeploymentError('Unterminated quoted string/identifier in SQL file.')
    return statements

def migration_statements():
    source=sql_without_comments(MIGRATION.read_text(encoding='utf-8-sig'))
    if re.search(r'(?i)\bCREATE\s+OR\s+REPLACE\b|\bUSING\s*\(',source):
        raise DeploymentError('Migration must not replace existing objects or use unqualified USING joins.')
    stmts=split_statements(source)
    found=[]
    for sql in stmts:
        m=re.match(r'(?is)^CREATE\s+VIEW\s+`?([A-Za-z0-9_]+)`?\s+AS\b',sql)
        if not m: raise DeploymentError('Migration contains a non-CREATE VIEW statement; refusing to deploy.')
        found.append(m.group(1))
    if found!=TARGETS:
        raise DeploymentError(f'Migration view list/order differs from reviewed target list: {found}')
    return stmts

def rollback_names():
    source=sql_without_comments(ROLLBACK.read_text(encoding='utf-8-sig'))
    names=re.findall(r'(?i)DROP\s+VIEW\s+IF\s+EXISTS\s+`?([A-Za-z0-9_]+)`?',source)
    if names!=list(reversed(TARGETS)):
        raise DeploymentError(f'Rollback object list/order differs from reviewed targets: {names}')
    return names

def artifacts_check():
    if not MIGRATION.is_file() or not ROLLBACK.is_file(): raise DeploymentError('Migration or rollback file is missing.')
    stmts=migration_statements(); drops=rollback_names()
    validation=sql_without_comments((ROOT/'sql/rbi_step16c_reporting_validation.sql').read_text(encoding='utf-8-sig'))
    if re.search(r'(?i)\bUSING\s*\(',validation):
        raise DeploymentError('Post-deployment validation contains an unqualified USING join.')
    if re.search(r'(?i)\b(CREATE|DROP|ALTER|INSERT|UPDATE|DELETE)\b',validation):
        raise DeploymentError('Post-deployment validation must remain read-only.')
    print(f'Artifact check PASS: {len(stmts)} CREATE VIEW statements; rollback targets {len(drops)} views in reverse dependency order.')
    print('Post-deployment checks are read-only and use explicit join predicates. No DB connection or DDL was used.')

def qname(name):
    if not re.fullmatch(r'[A-Za-z0-9_]+',name): raise DeploymentError(f'Unsafe identifier: {name!r}')
    return '`'+name+'`'

def scalar(cur,sql,args=()):
    cur.execute(sql,args); row=cur.fetchone(); return row[0] if row else None

def view_names(cur):
    cur.execute("SELECT TABLE_NAME FROM information_schema.VIEWS WHERE TABLE_SCHEMA=%s",(DB_NAME,))
    return {r[0] for r in cur.fetchall()}

def table_names(cur):
    cur.execute("SELECT TABLE_NAME FROM information_schema.TABLES WHERE TABLE_SCHEMA=%s AND TABLE_TYPE='BASE TABLE'",(DB_NAME,))
    return {r[0] for r in cur.fetchall()}

def show_create(cur,kind,name):
    cur.execute(f'SHOW CREATE {kind} {qname(DB_NAME)}.{qname(name)}')
    row=cur.fetchone()
    if not row or len(row)<2 or not row[1]: raise DeploymentError(f'Cannot inspect existing {kind.lower()} definition for {name}; SHOW privileges are required.')
    return row[1]

def canonical_conflict_sql(alias=''):
    p=(alias+'.') if alias else ''
    can=f"{p}`canonical_observation_key`"; value=f"{p}`value`"; status=f"{p}`value_status`"
    key=f"NULLIF(TRIM({can}),'')"
    valclass=f"CASE WHEN {status} IN ('ok','text_ok') AND NULLIF(TRIM({value}),'') IS NOT NULL THEN CONCAT('V:',CAST(CAST({value} AS DECIMAL(30,18)) AS CHAR)) ELSE 'N:' END"
    return key,valclass

def preflight(cur):
    # The caller starts a READ ONLY transaction. No session settings are changed.
    version=scalar(cur,'SELECT VERSION()')
    if not version or not re.match(r'^8\.',str(version)):
        raise DeploymentError(f'MySQL 8.x is required for this reviewed migration; server reports {version!r}.')
    mode=scalar(cur,'SELECT @@SESSION.sql_mode') or ''
    if 'ONLY_FULL_GROUP_BY' not in {x.strip().upper() for x in mode.split(',')}:
        raise DeploymentError('ONLY_FULL_GROUP_BY is not enabled; the deployment requires it to remain enabled.')
    cur.execute("SELECT TABLE_NAME,TABLE_TYPE FROM information_schema.TABLES WHERE TABLE_SCHEMA=%s AND TABLE_NAME IN (%s,%s)",(DB_NAME,RAW,NUMERIC))
    core={r[0]:r[1] for r in cur.fetchall()}
    if core.get(RAW)!='BASE TABLE' or core.get(NUMERIC)!='VIEW':
        raise DeploymentError(f'Expected raw table and numeric view not found: {core}')
    cur.execute("SELECT COLUMN_NAME FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=%s AND TABLE_NAME=%s",(DB_NAME,RAW))
    rawcols={r[0] for r in cur.fetchall()}
    required={'observation_key','canonical_observation_key','value','value_status','reporting_period','source_file'}
    if required-rawcols: raise DeploymentError(f'Raw table is missing required columns: {sorted(required-rawcols)}')
    added_columns={'canonical_key_clean','release_key_v1','business_key_v1','reporting_key_v1',
      'key_origin_v1','numeric_value_v1','release_candidate_rows','numeric_candidate_rows',
      'distinct_numeric_values','resolution_status','latest_reporting_period','latest_release_count',
      'release_trust_basis_v1','trust_basis_v1','aggregation_guard_v1','resolution_status_v1'}
    collisions=rawcols & added_columns
    if collisions: raise DeploymentError(f'Raw schema already contains proposed view aliases: {sorted(collisions)}')
    cur.execute("SELECT COLUMN_NAME FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=%s AND TABLE_NAME=%s",(DB_NAME,NUMERIC))
    numcols={r[0] for r in cur.fetchall()}
    if not {'observation_key','numeric_value'}<=numcols: raise DeploymentError(f'Numeric view columns are not as expected: {sorted(numcols)}')
    collisions=[]
    cur.execute("SELECT TABLE_NAME,TABLE_TYPE FROM information_schema.TABLES WHERE TABLE_SCHEMA=%s AND TABLE_NAME IN ("+','.join(['%s']*len(TARGETS))+')',(DB_NAME,*TARGETS))
    collisions=cur.fetchall()
    if collisions: raise DeploymentError(f'Target names already exist; CREATE will not replace anything: {collisions}')
    raw_count=scalar(cur,f'SELECT COUNT(*) FROM {qname(RAW)}')
    numeric_count=scalar(cur,f'SELECT COUNT(*) FROM {qname(NUMERIC)}')
    mismatch=scalar(cur,f"""SELECT COUNT(*) FROM {qname(RAW)} r
      LEFT JOIN {qname(NUMERIC)} v ON v.observation_key=r.observation_key
      WHERE r.value_status IN ('ok','text_ok') AND
       (v.observation_key IS NULL OR NOT (v.numeric_value <=> CAST(TRIM(r.value) AS DECIMAL(30,18))))""")
    clean,valclass=canonical_conflict_sql()
    group_count=scalar(cur,f"""SELECT COUNT(*) FROM (
      SELECT {clean} AS clean_key FROM {qname(RAW)}
      WHERE {clean} IS NOT NULL GROUP BY {clean}
      HAVING COUNT(DISTINCT {valclass})>1) conflicts""")
    ckey,cval=canonical_conflict_sql('c')
    rkey,_=canonical_conflict_sql('r')
    detail_count=scalar(cur,f"""SELECT COUNT(*) FROM {qname(RAW)} r JOIN (
      SELECT {ckey} AS clean_key FROM {qname(RAW)} c
      WHERE {ckey} IS NOT NULL GROUP BY {ckey}
      HAVING COUNT(DISTINCT {cval})>1) conflicts ON {rkey}=conflicts.clean_key""")
    checks={'raw_rows':raw_count,'numeric_rows':numeric_count,'canonical_groups':group_count,
            'canonical_detail_rows':detail_count,'numeric_mismatches':mismatch}
    if checks!= {k:EXPECTED[k] for k in checks}: raise DeploymentError(f'Live preflight does not match approved baseline: {checks}')
    raw_ddl=show_create(cur,'TABLE',RAW)
    numeric_ddl=show_create(cur,'VIEW',NUMERIC)
    old_views=view_names(cur); old_tables=table_names(cur); old_mode=mode
    print('Read-only preflight PASS:')
    for k,v in checks.items(): print(f'  {k}: {v}')
    print(f'  server: MySQL {version}; ONLY_FULL_GROUP_BY: enabled')
    print(f'  target names absent: {len(TARGETS)}')
    return {'raw_ddl':raw_ddl,'numeric_ddl':numeric_ddl,'views':old_views,'tables':old_tables,'sql_mode':old_mode}

def postvalidate(cur,before):
    version=scalar(cur,'SELECT VERSION()')
    mode=scalar(cur,'SELECT @@SESSION.sql_mode') or ''
    if mode!=before['sql_mode']: raise DeploymentError('Session SQL mode changed unexpectedly during deployment.')
    nowviews=view_names(cur); nowtables=table_names(cur)
    if nowviews-before['views']!=set(TARGETS): raise DeploymentError(f'Unexpected view changes: added={nowviews-before["views"]}, removed={before["views"]-nowviews}')
    if nowtables!=before['tables']: raise DeploymentError('Base-table inventory changed unexpectedly.')
    if show_create(cur,'TABLE',RAW)!=before['raw_ddl']: raise DeploymentError('Raw table definition changed unexpectedly.')
    if show_create(cur,'VIEW',NUMERIC)!=before['numeric_ddl']: raise DeploymentError('Existing numeric view definition changed unexpectedly.')
    for name in TARGETS:
        cur.execute("SELECT TABLE_TYPE FROM information_schema.TABLES WHERE TABLE_SCHEMA=%s AND TABLE_NAME=%s",(DB_NAME,name))
        r=cur.fetchone()
        if not r or r[0]!='VIEW': raise DeploymentError(f'{name} was not created as a view.')
    checks={
      'raw_rows':scalar(cur,f'SELECT COUNT(*) FROM {qname(RAW)}'),
      'numeric_rows':scalar(cur,f'SELECT COUNT(*) FROM {qname(NUMERIC)}'),
      'lineage_rows':scalar(cur,'SELECT COUNT(*) FROM vw_rbi_lineage_v1'),
      'source_lineage_rows':scalar(cur,'SELECT COUNT(*) FROM vw_rbi_source_lineage_v1'),
      'release_rows':scalar(cur,'SELECT COUNT(*) FROM vw_rbi_release_observations_v1'),
      'trusted_rows':scalar(cur,'SELECT COUNT(*) FROM vw_rbi_trusted_observations_v1'),
      'unresolved_rows':scalar(cur,'SELECT COUNT(*) FROM vw_rbi_unresolved_conflicts_v1'),
    }
    for k in ('raw_rows','numeric_rows','lineage_rows','source_lineage_rows','release_rows','trusted_rows','unresolved_rows'):
        if checks[k]!=EXPECTED[k]: raise DeploymentError(f'Post-validation {k}: got {checks[k]}, expected {EXPECTED[k]}.')
    clean,valclass=canonical_conflict_sql()
    checks['canonical_groups']=scalar(cur,f"""SELECT COUNT(*) FROM (
      SELECT {clean} AS clean_key FROM {qname(RAW)}
      WHERE {clean} IS NOT NULL GROUP BY {clean}
      HAVING COUNT(DISTINCT {valclass})>1) conflicts""")
    ckey,cval=canonical_conflict_sql('c'); rkey,_=canonical_conflict_sql('r')
    conflict_rows=f"""(SELECT r.observation_key FROM {qname(RAW)} r JOIN (
      SELECT {ckey} AS clean_key FROM {qname(RAW)} c
      WHERE {ckey} IS NOT NULL GROUP BY {ckey}
      HAVING COUNT(DISTINCT {cval})>1) conflicts ON {rkey}=conflicts.clean_key)"""
    checks['canonical_detail_rows']=scalar(cur,f'SELECT COUNT(*) FROM {conflict_rows} c')
    checks['canonical_rows_missing_from_quarantine']=scalar(cur,f"""SELECT COUNT(*) FROM {conflict_rows} c
      LEFT JOIN vw_rbi_unresolved_conflicts_v1 u ON u.observation_key=c.observation_key
      WHERE u.observation_key IS NULL""")
    checks['trusted_conflict_rows']=scalar(cur,f"""SELECT COUNT(*) FROM vw_rbi_trusted_observations_v1 t
      JOIN {conflict_rows} c ON c.observation_key=t.observation_key""")
    checks['numeric_mismatches']=scalar(cur,f"""SELECT COUNT(*) FROM {qname(RAW)} r
      LEFT JOIN {qname(NUMERIC)} v ON v.observation_key=r.observation_key
      WHERE r.value_status IN ('ok','text_ok') AND
       (v.observation_key IS NULL OR NOT (v.numeric_value <=> CAST(TRIM(r.value) AS DECIMAL(30,18))))""")
    checks['trusted_unresolved_overlap']=scalar(cur,"SELECT COUNT(*) FROM vw_rbi_trusted_observations_v1 t JOIN vw_rbi_unresolved_conflicts_v1 u ON u.observation_key=t.observation_key")
    checks['trusted_business_duplicate_groups']=scalar(cur,"SELECT COUNT(*) FROM (SELECT t.business_key_v1 FROM vw_rbi_trusted_observations_v1 t GROUP BY t.business_key_v1 HAVING COUNT(*)<>1) d")
    checks['release_key_duplicate_groups']=scalar(cur,"SELECT COUNT(*) FROM (SELECT h.reporting_key_v1 FROM vw_rbi_release_observations_v1 h GROUP BY h.reporting_key_v1 HAVING COUNT(*)<>1) d")
    checks['trusted_source_missing']=scalar(cur,f"SELECT COUNT(*) FROM vw_rbi_trusted_observations_v1 t LEFT JOIN {qname(RAW)} r ON r.observation_key=t.observation_key WHERE r.observation_key IS NULL")
    checks['unresolved_source_missing']=scalar(cur,f"SELECT COUNT(*) FROM vw_rbi_unresolved_conflicts_v1 u LEFT JOIN {qname(RAW)} r ON r.observation_key=u.observation_key WHERE r.observation_key IS NULL")
    checks['lineage_missing']=scalar(cur,f"SELECT COUNT(*) FROM {qname(RAW)} r LEFT JOIN vw_rbi_lineage_v1 l ON l.observation_key=r.observation_key WHERE l.observation_key IS NULL")
    checks['latest_release_mismatches']=scalar(cur,"""SELECT COUNT(*) FROM vw_rbi_trusted_observations_v1 t
      JOIN vw_rbi_latest_release_v1 lr ON lr.business_key_v1=t.business_key_v1
      WHERE t.reporting_period<>lr.latest_reporting_period OR lr.latest_release_count<>1""")
    checks['duplicate_numeric_extras']=scalar(cur,"""SELECT COALESCE(SUM(p.numeric_candidate_rows-1),0)
      FROM vw_rbi_reporting_profile_v1 p WHERE p.resolution_status='CONSENSUS' AND p.numeric_candidate_rows>1""")
    # release_rows contains trusted current and earlier release history. It is
    # disjoint from unresolved candidates; nonnumeric raw rows outside quarantine
    # are the final accounted bucket. Other checks above enforce unique keys,
    # quarantine overlap rules, duplicate counts, and source traceability.
    nonnumeric_rows=scalar(cur,f"""SELECT COUNT(*) FROM {qname(RAW)} r
      LEFT JOIN vw_rbi_unresolved_conflicts_v1 u ON u.observation_key=r.observation_key
      WHERE r.value_status NOT IN ('ok','text_ok') AND u.observation_key IS NULL""")
    checks['unaccounted_raw_rows']=checks['raw_rows']-checks['release_rows']-checks['unresolved_rows']-nonnumeric_rows
    expected={**EXPECTED,'canonical_rows_missing_from_quarantine':0,'trusted_conflict_rows':0,
      'trusted_unresolved_overlap':0,'trusted_business_duplicate_groups':0,
      'release_key_duplicate_groups':0,'trusted_source_missing':0,'unresolved_source_missing':0,
      'lineage_missing':0,'latest_release_mismatches':0,'duplicate_numeric_extras':0,'unaccounted_raw_rows':0}
    for k,v in expected.items():
        if checks.get(k)!=v: raise DeploymentError(f'Post-validation {k}: got {checks.get(k)}, expected {v}.')
    cur.execute('SELECT t.layout,COUNT(*) FROM vw_rbi_trusted_observations_v1 t GROUP BY t.layout')
    trusted_by_layout=dict(cur.fetchall())
    if trusted_by_layout!=EXPECTED_TRUSTED: raise DeploymentError(f'Trusted-by-layout mismatch: {trusted_by_layout}')
    cur.execute('SELECT u.layout,COUNT(DISTINCT u.business_key_v1),COUNT(*) FROM vw_rbi_unresolved_conflicts_v1 u GROUP BY u.layout')
    unresolved_by_layout={r[0]:(r[1],r[2]) for r in cur.fetchall()}
    if unresolved_by_layout!=EXPECTED_UNRESOLVED: raise DeploymentError(f'Unresolved-by-layout mismatch: {unresolved_by_layout}')
    checks['trusted_by_layout']=trusted_by_layout; checks['unresolved_by_layout']=unresolved_by_layout
    print('Post-deployment validation PASS:')
    for k,v in checks.items(): print(f'  {k}: {v}')

def cleanup_created(cur,created):
    remaining=[]; cleaned=[]
    for name in reversed(created):
        try:
            cur.execute("SELECT TABLE_TYPE FROM information_schema.TABLES WHERE TABLE_SCHEMA=%s AND TABLE_NAME=%s",(DB_NAME,name))
            obj=cur.fetchone()
            if obj and obj[0]=='VIEW':
                cur.execute(f'DROP VIEW IF EXISTS {qname(DB_NAME)}.{qname(name)}')
            cleaned.append(name)
        except Exception as e:
            remaining.append((name,str(e)))
    return cleaned,remaining

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--check-artifacts',action='store_true',help='Validate migration/rollback contents locally; no DB connection.')
    ap.add_argument('--preflight-only',action='store_true',help='Run secure read-only database preflight and stop before confirmation/DDL.')
    args=ap.parse_args()
    if args.check_artifacts:
        artifacts_check(); return 0
    stmts=migration_statements(); rollback_names()
    try: import mysql.connector
    except ImportError as e: raise DeploymentError('Install mysql-connector-python in the active Python environment.') from e
    password=os.getenv('MYSQL_PASSWORD')
    if password is None: password=getpass.getpass('MySQL password (input hidden): ')
    conn=mysql.connector.connect(host=os.getenv('MYSQL_HOST','127.0.0.1'),port=int(os.getenv('MYSQL_PORT','3306')),
      user=os.getenv('MYSQL_USER','root'),password=password,database=DB_NAME,connection_timeout=10)
    cur=conn.cursor(); created=[]; before=None
    try:
        cur.execute('START TRANSACTION READ ONLY')
        before=preflight(cur)
        conn.rollback()
        if args.preflight_only:
            print('Preflight-only requested. No DDL was executed.')
            return 0
        confirmation=input('Type APPLY RBI REPORTING V1 to create the eight reporting views: ').strip()
        if confirmation!='APPLY RBI REPORTING V1':
            print('Confirmation did not match. No DDL was executed.')
            return 2
        # CREATE VIEW implicitly commits in MySQL. Track each acknowledged creation;
        # on any failure, DROP only those views in reverse dependency order.
        for statement_no,(name,sql) in enumerate(zip(TARGETS,stmts),start=1):
            try:
                cur.execute(sql)
            except Exception as ddl_error:
                preview=' '.join(sql.split())[:220]
                raise DeploymentError(
                    f'CREATE VIEW {name} failed at statement {statement_no}/{len(stmts)}: '
                    f'{ddl_error}; SQL: {preview}'
                ) from ddl_error
            created.append(name)
            print(f'Created {name}')
        cur.execute('START TRANSACTION READ ONLY')
        postvalidate(cur,before)
        conn.rollback()
        print('Deployment completed and validated. No raw rows or existing views were modified.')
        return 0
    except Exception as e:
        try: conn.rollback()
        except Exception: pass
        if created:
            cleaned,remaining=cleanup_created(cur,created)
            print(f'DDL was implicitly committed statement by statement. Cleanup dropped acknowledged views: {cleaned}')
            if remaining: print(f'Cleanup incomplete; inspect these view objects: {remaining}')
            else: print('Rollback cleanup completed for this run\'s acknowledged view creations.')
        else:
            print('No acknowledged views were created; no rollback DDL was needed.')
        unknown=[]
        for name in TARGETS:
            if name in created: continue
            try:
                cur.execute("SELECT TABLE_TYPE FROM information_schema.TABLES WHERE TABLE_SCHEMA=%s AND TABLE_NAME=%s",(DB_NAME,name))
                found=cur.fetchone()
                if found: unknown.append((name,found[0]))
            except Exception:
                unknown.append((name,'state unavailable; inspect manually'))
        if unknown: print(f'Unacknowledged target state was not dropped for safety; inspect: {unknown}')
        raise DeploymentError(str(e)) from e
    finally:
        cur.close(); conn.close()

if __name__=='__main__':
    try: sys.exit(main())
    except DeploymentError as e:
        print(f'DEPLOYMENT STOPPED: {e}',file=sys.stderr); sys.exit(1)
