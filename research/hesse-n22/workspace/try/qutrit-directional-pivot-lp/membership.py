"""Numerical separation for the correct all-axis predicate on the archived cases."""
import json,sys
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'qutrit-irreducible-g1'))
from alignment import hamiltonian,separate
from polish_cut import lower_bound
COST=43253/4759518
f=np.load(HERE/'cases.npz')
result={}
for key in f.files:
    if not key.endswith('.c'): continue
    name=key[:-2]
    c,R,Y=(f[name+'.'+v] for v in ('c','R','Y'))
    H=hamiltonian(c,R,Y)
    if name.startswith('pool'):
        bound=lower_bound(H)
    else:
        bound=0.
    # An upper witness at a contact suffices on excluded flag cases; polish the remaining cases.
    axes=R
    if bound<COST and name.startswith('pool'):
        res=separate(H,R)
        axes=np.vstack([R,res[1]]) if np.asarray(res[1]).shape==(3,) else R
    V=(axes[:,:,None]*axes[:,None,:]).reshape(-1,9)
    upper=float(np.einsum('bi,ij,bj->b',V.conj(),H,V).real.min())
    result[name]=[bound,upper]
(HERE/'membership.json').write_text(json.dumps(result,indent=2))
print('float accepted, excluded, unresolved:',sum(l>COST+1e-8 for l,u in result.values()),sum(u<COST for l,u in result.values()),sum(l<=COST+1e-8<=u for l,u in result.values()))
