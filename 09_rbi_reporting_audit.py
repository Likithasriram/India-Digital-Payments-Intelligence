"""Step 16 source-only checks for RBI reporting readiness; no DB writes or connections."""
import csv, collections, decimal, pathlib, sys
ROOT=pathlib.Path(__file__).resolve().parent
SRC=ROOT/"outputs/clean/rbi_payment_indicators_long.csv"
OUT=ROOT/"outputs/audit"
D=decimal.Decimal
with SRC.open(encoding="utf-8-sig",newline="") as f: rows=list(csv.DictReader(f))
def value(r):
    s=(r.get("value") or "").strip()
    if not s: return None
    try: return D(s)
    except decimal.InvalidOperation: return None
groups=collections.defaultdict(list)
for r in rows: groups[(r.get("canonical_observation_key") or "").strip()].append(r)
blank=groups.pop("",[])
conflicts={k:v for k,v in groups.items() if len(v)>1 and len({value(x) for x in v})>1}
assert len(rows)==33420, f"Unexpected source row count: {len(rows)}"
assert len(conflicts)==51, f"Expected 51 keyed conflicts, found {len(conflicts)}"
assert len(blank)==27552, f"Unexpected unkeyed rows: {len(blank)}"
# preferred_release is only meaningful for fraud historical copies; require exactly one latest-release flag per key.
bykey=collections.defaultdict(list)
for r in rows:
    if r.get("layout")=="FRAUD_MONTHLY" and r.get("canonical_observation_key"):
        bykey[r["canonical_observation_key"]].append(r)
issues=[]
for k,rs in bykey.items():
    latest=max(r.get("reporting_period","") for r in rs)
    flagged=[r for r in rs if r.get("preferred_release")=="TRUE"]
    if len(flagged)!=1 or flagged[0].get("reporting_period")!=latest:
        issues.append((k,latest,len(flagged)))
assert not issues, f"Preferred release exceptions: {len(issues)}"
print(f"PASS rows={len(rows)} unkeyed={len(blank)} populated_conflicts={len(conflicts)} fraud_preferred_exceptions={len(issues)}")
print("Numeric conflict details and layout guidance: outputs/audit/rbi_step16_*.csv")
