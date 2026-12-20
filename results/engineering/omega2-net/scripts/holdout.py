# (c) 2026 Vlad-Andrei Pomirleanu
"""Materialize only frozen identifiers. Do not select on geometry scores."""
import json,os,sys,hashlib,pickle
from pathlib import Path
import numpy as np
from metadata import check, candidates

def build():
    import gemmi
    from release_gate import verify_local
    verify_local()
    splits=json.loads(Path("protocol/holdout_draft.json").read_text())
    spec=json.loads(Path("protocol/acceptance.json").read_text())
    check(splits,spec["holdout"]["bounds"])
    pool=candidates()
    root=Path(os.environ["OMEGA_INPUT"]).parent
    sys.path.insert(0,str(Path('controls').resolve()))
    from assemble import features
    data={}
    excluded={}
    for group,entries in splits.items():
        data[group]=[]
        for key,s in entries.items():
            if pool[key]!=s:raise ValueError("metadata")
            b=gemmi.cif.read(str(root/"raw/pdb"/(key+".cif.gz"))).sole_block()
            structure=gemmi.make_structure_from_block(b)
            chains=[c.get_polymer() for c in structure[0] if len(c.get_polymer())]
            if len(chains)!=1 or len(chains[0])!=len(s):
                excluded[key]="chain coverage"
                continue
            try:
                points=np.array([[list(r[a][0].pos) for a in ("C4'","C1'")] for r in chains[0]])
            except (IndexError,KeyError,RuntimeError):
                excluded[key]="missing site"
                continue
            if not np.isfinite(points).all():
                excluded[key]="nonfinite"
                continue
            record=features(dict(id=key,seq=s,X=points[:,0]),True)
            data[group].append(record)
    valid={g:{x['id']:splits[g][x['id']] for x in rows} for g,rows in data.items()}
    active=True
    try:check(valid,spec["holdout"]["bounds"])
    except (ValueError,AssertionError):active=False
    payload=pickle.dumps(data,protocol=5)
    Path('.cache/holdout.pkl').write_bytes(payload)
    report=dict(included=valid,excluded=excluded,overlap=active,sha256=hashlib.sha256(payload).hexdigest())
    Path('results/holdout.json').write_text(json.dumps(report,indent=2))
    print({k:len(v) for k,v in valid.items()},active)
if __name__=="__main__":build()

