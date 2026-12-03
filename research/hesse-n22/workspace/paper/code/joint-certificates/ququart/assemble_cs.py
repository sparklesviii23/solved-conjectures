"""Combine the previously archived proposals and the new contraction repairs."""
from pathlib import Path
import json,gzip,itertools
root=Path(__file__).resolve().parent
old=root.parents[1]/'reducible'
repairs={}
with gzip.open(root/'cs_repair.gz','rt') as f:
    for line in f:
        key,flag,values=json.loads(line)
        repairs[tuple(key)]=(flag,values)
exception=set(map(tuple,json.loads((old/'double_pending.json').read_text())))
pairs=[(a,b) for a in range(1,26) for b in range(a,26-a)]
with gzip.open(old/'double_edges.gz','rt') as f,gzip.open(root/'cs_edges.gz','wt',compresslevel=6) as out:
    for A,B in itertools.combinations_with_replacement(pairs,2):
        for m in range(1,16):
            key=(*A,*B,m)
            if key not in exception:
                original,values=json.loads(next(f))
                assert original==list(key)
            else: assert key in repairs
            if key in repairs:
                flag,values=repairs.pop(key)
            else: flag=0
            out.write(json.dumps([key,flag,values],separators=(',',':'))+'\n')
    assert not repairs and next(f,None) is None
