# (c) 2026 Vlad-Andrei Pomirleanu
"""Replay the metadata restrictions without selecting on coordinates."""
from metadata import *
from pathlib import Path
from release_gate import verify_local
import hashlib,sys
def replay():
    verify_local()
    root=Path('results')
    pool=candidates()
    splits=json.load(open('protocol/holdout_draft.json'))
    bounds=json.load(open('protocol/acceptance.json'))['holdout']['bounds']
    check(splits,bounds)
    h=json.load(open(root/'holdout.json'))
    used=set()
    ids=set()
    counts={}
    for g,group in splits.items():
        assert not ids.intersection(group)
        ids.update(group)
        for k,s in group.items():
            assert pool[k]==s
            used.add(s)
        val=h['included'][g]
        assert val=={k:s for k,s in group.items() if k not in h['excluded']}
        counts[g]=[sum(a<=len(s)<b for s in val.values()) for a,b in zip(bounds,bounds[1:])]
    assert set(h['excluded'])<=ids
    assert h['overlap']==all(all(x) for x in counts.values())
    assert hashlib.sha256(Path('.cache/holdout.pkl').read_bytes()).hexdigest()==h['sha256']
    left={k:v for k,v in pool.items() if v not in used}
    feasible=True
    try:select(left,bounds)
    except ValueError as exc:
        if 'infeasible' not in str(exc).lower():raise
        feasible=False
    return dict(bin_edges=bounds,counts=counts,exclusions=dict(Counter(h['excluded'].values())),unused_sequences=len(set(left.values())),remaining_design_feasible=feasible)
if __name__=='__main__':
    text=json.dumps(replay(),indent=2)
    dest=Path('results/split_check.json')
    if '--write' in sys.argv:dest.write_text(text)
    assert text==dest.read_text()
    print(text)

