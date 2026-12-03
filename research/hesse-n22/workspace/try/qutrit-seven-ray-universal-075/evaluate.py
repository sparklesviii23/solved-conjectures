"""Independent unrestricted ternary SDP, finite-library reproduction and dual starts."""
import json,sys,os
from pathlib import Path
import numpy as np
from multiprocessing import Pool
from seeds import ROOT,OLD,unpack
from lock import Lock,perp_basis
from kappa import kappa_star
from lib56 import bases56
from game import master
from pullback import library_value
from itertools import combinations
def starts(r):
    bases=bases56(r);full=list(bases)
    for i,j,k in combinations(range(7),3):
        for a,b,c in [(i,j,k),(j,k,i),(k,i,j)]:
            v=perp_basis(r[a]);m=v.conj().T@r[[b,c]].T
            lens=np.linalg.norm(m,axis=0)
            if min(lens)<1e-8:continue
            u,s,h=np.linalg.svd(m/lens)
            if min(s)<1e-8:continue
            full.append(np.column_stack([r[a],v@u@h]))
    return bases,full
def calc(case):
    r=unpack(case['r']); lk=Lock(7);lk.prepare(r)
    sol=lk.solve(1/12)
    return dict(name=case['name'],eps=float(sol.x[-1]),status=str(sol.status))
def details(case):
    r=unpack(case['r']);lk=Lock(7); val,x=lk.best(r,lo=.70,hi=1,steps=17)
    assert x is not None
    b,f=starts(r)
    s,y=master(r,f,1/12)
    out=dict(name=case['name'],unrestricted=val,eps_static=s,solver_width=.3/2**17,costs=y.tolist(),
             masses=[float(z[0]) for z in lk.stats(x)],cond=kappa_star(r)[0])
    if case['name'] in ('Hesse','fail56-0','anch-0'):
        out['v56']=library_value(r,b);out['vexpanded']=library_value(r,f)
    return out
if __name__=='__main__':
    data=json.loads((ROOT/'seeds.json').read_text())
    with Pool(4) as pool:
        a=list(pool.imap_unordered(calc,data));(ROOT/'cpu-screen.json').write_text(json.dumps(a))
        by={r['name']:r for r in data}
        names=[r['name'] for r in data if r.get('keep')]+[r['name'] for r in sorted(a,key=lambda x:x['eps'])[:10]]
        names=list(dict.fromkeys(names));out=[]
        for r in pool.imap_unordered(details,[by[n] for n in names]):
            out.append(r);(ROOT/'cpu-details.json').write_text(json.dumps(out))
            print(r['name'],r['unrestricted'],flush=True)
