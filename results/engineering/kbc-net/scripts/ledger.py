"""Reconcile per-application resource charges. Vlad-Andrei Pomirleanu."""
import datetime,json,subprocess
from decimal import Decimal
from pathlib import Path
p=Path("results/modal_ledger.json")
d=json.loads(p.read_text())
def modal(*cmd):
    return json.loads(subprocess.check_output([".venv/bin/modal",*cmd,"--json"],text=True))
d['running_containers']=len(modal("container","list"))
d['checked_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
start=datetime.datetime.fromtimestamp(d["jobs"][0]["start_ns"]/1e9,datetime.timezone.utc).date()
rows=modal("billing","report","--for","today","-r","h","--show-resources")
for job in d['jobs']:
    selected=[r for r in rows if r["object_id"]==job["app_id"]]
    job['resources']=selected
    if selected:
        job['billed_usd']=str(sum(Decimal(r['cost']) for r in selected))
d['total_usd']=str(sum(Decimal(job['billed_usd']) for job in d['jobs'])) if all(j['billed_usd'] for j in d['jobs']) else None
p.write_text(json.dumps(d,indent=2))
print(d['running_containers'],d['total_usd'])
assert not d['running_containers'] and d['total_usd'] is not None and Decimal(d['total_usd'])<=d['cap_usd']
