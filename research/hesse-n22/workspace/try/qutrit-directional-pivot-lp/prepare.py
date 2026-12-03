"""Build the named sanity cases and reproduce the archived case numbering."""
import json,sys
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'qutrit-core4-proof'))
from pg import lift,flagged_tetrahedron,trine_flag
from core import solve2
def main():
    out={}
    def add(name,c,R,y,flag=-1):
        y=np.array(y).copy()
        y[:,0]=np.maximum(np.linalg.norm(y[:,1:],axis=1),y[:,0])
        y/=2*c@y[:,0]
        Y=lift(R,y)
        out[name]=(c,R,Y,np.array(flag))
    for name,make in [('tet',flagged_tetrahedron),('trine',trine_flag)]:
        c,R=make()
        for rule in ('Core-4','G1'):
            _,y=solve2(c,R,rule,tol=1e-10)
            add(name+'-'+rule,c,R,y,len(c)-1)
    source=HERE.parent/'qutrit-irreducible-g1-rerun'
    for path in sorted(source.glob('n*.json')):
        eligible=[r for r in json.loads(path.read_text()) if r['lower']>=43253/1586506]
        for r in sorted(eligible,key=lambda v:v['rules']['G1'][0])[:2]+[max(eligible,key=lambda v:v['lower'])]:
            c=np.array(r['c']); R=np.array(r['re'])+1j*np.array(r['im'])
            y=np.array(r['rules']['G1'][1])
            add('pool'+str(len(out)-4),c,R,y)
            iso=np.zeros_like(y); iso[:,0]=1/6
            add('pool'+str(len(out)-4),c,R,iso)
    active=np.load(HERE.parent/'qutrit-pivot-bochner-bessel-rerun/permutation_sum_witness.npz')
    flat={name+'.'+key:val for name,case in out.items() for key,val in zip(('c','R','Y','flag'),case)}
    np.savez_compressed(HERE/'cases.npz',**flat,old_ids=active['case_and_labels'],old_weights=active['weights'])
if __name__=='__main__': main()
