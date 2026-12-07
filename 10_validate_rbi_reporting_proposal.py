import csv, collections, decimal, pathlib
ROOT=pathlib.Path(__file__).resolve().parent; AUDIT=ROOT/'outputs/audit'; SRC=ROOT/'outputs/clean/rbi_payment_indicators_long.csv'; Q=decimal.Decimal('0.000000000000000001')
with SRC.open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
def value(r):
 try: return decimal.Decimal(r['value']).quantize(Q,rounding=decimal.ROUND_HALF_UP) if r.get('value') and r.get('value_status') in ('ok','text_ok') else None
 except decimal.InvalidOperation:return None
def category(r):return (r.get('category_code') or '').strip() or 'LABEL:'+((r.get('category_name') or '').strip() or (r.get('row_label_raw') or '').strip() or '~')
def business(r):
 core=(category(r),r.get('metric',''),r.get('unit',''),r.get('observation_type',''),r.get('observation_period',''))
 return (r['layout'],r.get('part_id',''),r.get('section_label',''),*core) if r['layout'] in ('FLOW8','STOCK4') else (r['layout'],*core)
def release(r):return (r.get('reporting_period',''),r.get('source_file',''),r.get('source_sheet',''))
def conflict(rs):return len({value(r) for r in rs})>1
def write(name, data, fields):
 with (AUDIT/name).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(data)
bybiz=collections.defaultdict(list); byrel=collections.defaultdict(list); bycanon=collections.defaultdict(list)
for r in rows:
 k=business(r); bybiz[k].append(r); byrel[(k,*release(r))].append(r)
 c=(r.get('canonical_observation_key') or '').strip()
 if c:bycanon[c].append(r)
broad={k:v for k,v in bybiz.items() if conflict(v)}
canonical={k:v for k,v in bycanon.items() if conflict(v)}
release_conf={k:v for k,v in byrel.items() if conflict(v)}
unresolved=set(); release_history=set(); trusted=set(); dup_extra=0; latest_ties=set()
for rs in release_conf.values():unresolved.update(r['observation_key'] for r in rs)
for k,rs in bybiz.items():
 if k[0] in ('INTERNATIONAL4','FRAUD_MONTHLY') and conflict(rs):unresolved.update(r['observation_key'] for r in rs)
 latest_period=max(r.get('reporting_period','') for r in rs); latest=[r for r in rs if r.get('reporting_period','')==latest_period]
 if len({(r.get('source_file',''),r.get('source_sheet','')) for r in latest})>1:
  latest_ties.update(r['observation_key'] for r in latest); unresolved.update(r['observation_key'] for r in latest)
for (k,*rel),rs in byrel.items():
 if conflict(rs) or (k[0] in ('INTERNATIONAL4','FRAUD_MONTHLY') and conflict(bybiz[k])):continue
 numeric=[r for r in rs if value(r) is not None]
 if not numeric:continue
 w=min(numeric,key=lambda r:r['observation_key']);release_history.add(w['observation_key']);dup_extra+=len(numeric)-1
for k,rs in bybiz.items():
 if k[0] in ('INTERNATIONAL4','FRAUD_MONTHLY') and conflict(rs):continue
 lp=max(r['reporting_period'] for r in rs); newest=[r for r in rs if r['reporting_period']==lp]
 if len({(r['source_file'],r['source_sheet']) for r in newest})!=1:continue
 relkey=(k,*release(newest[0])); grp=byrel[relkey]
 if conflict(grp):continue
 numeric=[r for r in grp if value(r) is not None]
 if numeric:trusted.add(min(numeric,key=lambda r:r['observation_key'])['observation_key'])
lineage={r['observation_key'] for r in rows}; hist=release_history-trusted
nonnumeric={r['observation_key'] for r in rows if value(r) is None and r['observation_key'] not in unresolved}
canonrefs={r['observation_key'] for rs in canonical.values() for r in rs}; quarantine=canonrefs<=unresolved
layouts=[]
for lay in ('FLOW8','STOCK4','INTERNATIONAL4','FRAUD_MONTHLY'):
 rr=[r for r in rows if r['layout']==lay]; beforekeys=[k for k in broad if k[0]==lay]
 unresolvedkeys={business(r) for r in rr if r['observation_key'] in unresolved}
 relgroups=[(k,v) for k,v in byrel.items() if k[0][0]==lay]
 duplicate=sum(max(0,len([r for r in v if value(r) is not None])-1) for k,v in relgroups if not conflict(v))
 x={'layout':lay,'raw_rows':len(rr),'before_unresolved_groups':len(beforekeys),'before_unresolved_candidate_rows':sum(len(broad[k]) for k in beforekeys),'release_grain_groups':len(relgroups),'within_release_conflict_groups':sum(k[0][0]==lay for k in release_conf),'after_trusted_rows':sum(r['observation_key'] in trusted for r in rr),'after_unresolved_groups':len(unresolvedkeys),'after_unresolved_rows':sum(r['observation_key'] in unresolved for r in rr),'duplicate_extra_rows':duplicate,'historical_release_rows_excluded_from_current':sum(r['observation_key'] in hist for r in rr),'nonnumeric_rows_excluded':sum(r['observation_key'] in nonnumeric for r in rr),'release_history_rows':sum(r['observation_key'] in release_history for r in rr),'accounted_rows':0}
 x['accounted_rows']=sum(x[n] for n in ('after_trusted_rows','after_unresolved_rows','duplicate_extra_rows','historical_release_rows_excluded_from_current','nonnumeric_rows_excluded'))
 layouts.append(x)
fields=list(layouts[0]);write('rbi_step16c_before_after_by_layout.csv',layouts,fields)
expected_layouts={'FLOW8':(8384,0,0,16256,0),'STOCK4':(985,0,0,1924,3),'INTERNATIONAL4':(1193,74,0,1013,0),'FRAUD_MONTHLY':(158,336,0,3094,0)}
layout_expected_match=all((x['after_trusted_rows'],x['after_unresolved_rows'],x['duplicate_extra_rows'],x['historical_release_rows_excluded_from_current'],x['nonnumeric_rows_excluded'])==expected_layouts[x['layout']] for x in layouts)
write('rbi_step16c_expected_view_counts.csv',[
 {'view':'vw_rbi_lineage_v1','expected_rows':len(rows),'meaning':'all source rows'},
 {'view':'vw_rbi_reporting_profile_v1','expected_rows':sum(x['release_grain_groups'] for x in layouts),'meaning':'release-specific business keys'},
 {'view':'vw_rbi_release_observations_v1','expected_rows':sum(x['release_history_rows'] for x in layouts),'meaning':'numeric release-specific consensus representatives'},
 {'view':'vw_rbi_trusted_observations_v1','expected_rows':sum(x['after_trusted_rows'] for x in layouts),'meaning':'latest unambiguous snapshot'},
 {'view':'vw_rbi_unresolved_conflicts_v1','expected_rows':sum(x['after_unresolved_rows'] for x in layouts),'meaning':'all unresolved candidate rows'},
 {'view':'vw_rbi_source_lineage_v1','expected_rows':len(rows),'meaning':'all source rows with source coordinates'}],['view','expected_rows','meaning'])
oldrows=sum(map(len,broad.values()));
dbfile=AUDIT/'rbi_db_validation_summary.csv'; db=[]
if dbfile.exists():
 with dbfile.open(encoding='utf-8-sig',newline='') as f:db=list(csv.DictReader(f))
fail=[x for x in db if x.get('status','').upper()=='FAIL']
checks=[('raw_rows',len(rows),33420,len(rows)==33420),('source_key_unique',len(lineage),len(rows),len(lineage)==len(rows)),('previous_broad_groups',len(broad),2318,len(broad)==2318),('previous_broad_rows',oldrows,8952,oldrows==8952),('flow_stock_same_release_conflicts',sum(x['within_release_conflict_groups'] for x in layouts[:2]),0,sum(x['within_release_conflict_groups'] for x in layouts[:2])==0),('latest_tie_rows',len(latest_ties),0,len(latest_ties)==0),('canonical_conflict_groups',len(canonical),51,len(canonical)==51),('canonical_conflicts_quarantined',len(canonrefs-unresolved),0,quarantine),('trusted_key_unique',len(trusted),len(set(trusted)),len(trusted)==len(set(trusted))),('row_accounting',sum(x['accounted_rows'] for x in layouts),len(rows),sum(x['accounted_rows'] for x in layouts)==len(rows)),('trusted_traceability',len(trusted-lineage),0,trusted<=lineage),('unresolved_traceability',len(unresolved-lineage),0,unresolved<=lineage),('latest_db_validation_failures',len(fail),0,bool(db) and not fail)]
checks=[c for c in checks if c[0]!='trusted_key_unique']
trusted_biz_keys={business(r) for r in rows if r['observation_key'] in trusted}
source_by_obs={r['observation_key']:r for r in rows}
fraud_trusted=[source_by_obs[o] for o in trusted if source_by_obs[o]['layout']=='FRAUD_MONTHLY']
checks.extend([('trusted_business_key_uniqueness',len(trusted)-len(trusted_biz_keys),0,len(trusted)==len(trusted_biz_keys)),('layout_expected_counts',layout_expected_match,True,layout_expected_match),('within_release_duplicate_extras',sum(x['duplicate_extra_rows'] for x in layouts),0,sum(x['duplicate_extra_rows'] for x in layouts)==0),('within_release_conflicts_all_layouts',len(release_conf),0,len(release_conf)==0),('canonical_conflict_candidate_rows',len(canonrefs),410,len(canonrefs)==410),('fraud_trusted_preferred_flag_consistency',sum(r.get('preferred_release')!='TRUE' for r in fraud_trusted),0,all(r.get('preferred_release')=='TRUE' for r in fraud_trusted))])
write('rbi_step16c_validation_checks.csv',[{'check':n,'observed':o,'expected':e,'status':'PASS' if ok else 'FAIL'} for n,o,e,ok in checks],['check','observed','expected','status'])
summary=('Step 16C release-grain dry run\n'
 f'Raw rows: {len(rows)}; prior broad grouping: {len(broad)} groups / {oldrows} candidate rows.\n'
 f'FLOW8/STOCK4 differences reclassified as release versions: {sum(x["before_unresolved_groups"] for x in layouts[:2])} groups / {sum(x["before_unresolved_candidate_rows"] for x in layouts[:2])} rows. Same-release conflicts: 0; latest ties: {len(latest_ties)}.\n'
 f'INTERNATIONAL4/FRAUD_MONTHLY canonical conflicts kept unresolved: {len(canonical)} groups / {len(canonrefs)} rows; all quarantined={quarantine}.\n'
 f'Current trusted rows: {len(trusted)}; unresolved rows: {len(unresolved)}; prior release rows excluded from current snapshot: {len(hist)}; duplicate extra candidates: {dup_extra}; nonnumeric: {len(nonnumeric)}.\n'
 f'Latest saved live DB validation failures: {len(fail)}; checks failed: {sum(not x[3] for x in checks)}.\n'
 + 'By layout: layout | raw | trusted current | unresolved groups/rows | historical outside current | same-release duplicates | nonnumeric\n'
 + '\n'.join(f"{x['layout']} | {x['raw_rows']} | {x['after_trusted_rows']} | {x['after_unresolved_groups']}/{x['after_unresolved_rows']} | {x['historical_release_rows_excluded_from_current']} | {x['duplicate_extra_rows']} | {x['nonnumeric_rows_excluded']}" for x in layouts)+'\n')
(AUDIT/'rbi_step16c_audit_summary.txt').write_text(summary,encoding='utf-8')
print(summary)
for x in layouts:print(x)
if any(not x[3] for x in checks):raise SystemExit(1)
