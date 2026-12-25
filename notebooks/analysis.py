"""HealthInsight AI analysis: KPIs by department/facility/condition."""
import csv, json, os
from collections import defaultdict
BASE=os.path.join(os.path.dirname(__file__),"..")
rows=list(csv.DictReader(open(os.path.join(BASE,"data/patients_scored.csv"))))
print("Patients:",len(rows))
print("Readmission %:",round(100*sum(int(r["readmitted_30d"]) for r in rows)/len(rows),2))
for key in ["department","facility","risk_band"]:
    groups=defaultdict(list)
    for r in rows: groups[r[key]].append(r)
    print("\nBy",key)
    for k,v in sorted(groups.items()):
        print(k,len(v),"readmission%",round(100*sum(int(r["readmitted_30d"]) for r in v)/len(v),2))
print("\nSummary:",open(os.path.join(BASE,"data/summary.json")).read())
