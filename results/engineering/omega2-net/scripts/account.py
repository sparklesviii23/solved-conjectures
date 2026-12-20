# (c) 2026 Vlad-Andrei Pomirleanu
from decimal import Decimal
from pathlib import Path
import json

def verify(state,previous):
    def require(ok):
        if not ok:raise ValueError("Invalid resource record")
    def charges(j):
        require(j["resources"] and all(r['object_id']==j['app_id'] for r in j['resources']))
        amount=sum(Decimal(str(r['cost'])) for r in j["resources"])
        require(amount>=0 and amount==Decimal(str(j['billed_usd'])))
        return amount
    history=sum(charges(j) for j in previous['jobs'])
    require(history==Decimal(previous['total_usd'])==Decimal(state["prior_usd"])==Decimal('7.10637207'))
    require(state['running_containers']==0 and Decimal(state['increment_cap_usd'])==Decimal('4.80'))
    pending=Decimal(0)
    paid=Decimal(0)
    ids=set()
    last=0
    for j in state["jobs"]:
        require(j["app_id"] not in ids and j["start_ns"]>last and j["end_ns"]>j["start_ns"])
        ids.add(j["app_id"])
        last=j["end_ns"]
        require(j["gpu"] in ("L4","A100-80GB") and j["containers_after"]==0 and j["workers"]==1 and j["retries"]==0)
        plan=json.loads((Path("results")/j['phase']/"plan.json").read_text())
        require(plan['gpu']==j['gpu'] and plan['timeout']==j['timeout_s'])
        rate=Decimal('.00032') if j["gpu"]=="L4" else Decimal('.00090')
        reservation=(plan['timeout']+240)*rate+Decimal('.04')
        require(Decimal(j["reserve"])==reservation)
        if j["billed_usd"] is None:pending+=reservation
        else:paid+=charges(j)
    require(paid+pending<=Decimal('4.80') and history+paid+pending<=Decimal("11.91"))
    if pending:
        require(state['total_usd'] is None and state['increment_usd'] is None)
    else:
        require(Decimal(state['total_usd'])==history+paid and Decimal(state['increment_usd'])==paid)
    return history,paid,pending

