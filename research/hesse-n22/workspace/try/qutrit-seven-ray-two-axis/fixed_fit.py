"""Fit mixtures with one ray as the untouched column; proof records use decimal projectors."""
import json,sys
from itertools import combinations
from pathlib import Path
import numpy as np
import cvxpy as cp
from scipy.linalg import null_space
ROOT=Path(__file__).resolve().parent
OLD=ROOT.parent/'qutrit-seven-ray-universal-075'
SIGMA=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
GRID=10**11

def fit(case):
    ray0=np.array(case['r'][0])+1j*np.array(case['r'][1]);r=ray0/np.linalg.norm(ray0,axis=1)[:,None]
    P=np.einsum('ij,ik->ijk',r,r.conj());Q=np.eye(3)-P
    V=np.stack([null_space(row.conj()[None,:]) for row in r])
    blocks=np.array([v@SIGMA@v.conj().T for v in V])
    keys=[]
    active=case.get('allowed',list(range(7)))
    if 'blocks' in case and 'allowed' not in case:
        active=sorted({i for block in case['blocks'] for i in block['labels']})
    for T in combinations(active,3):
        if abs(np.linalg.det(r[list(T)]))<1e-8:continue
        for anchor in T:keys.append((anchor,*[l for l in T if l!=anchor]))
    M=len(keys)
    # A row (a,b) in the Lorentz cone represents a Q-plane pair
    # (aQ +/- b.sigma)/2. Each has trace a.
    t=cp.Variable((M,4));s=cp.Variable();constraints=[cp.SOC(t[:,0],t[:,1:],axis=1),cp.sum(t[:,0])==1]
    F=np.zeros((7,M,4,3,3),complex)
    for k,(i,j,l) in enumerate(keys):
        F[i,k,0]=P[i];F[j,k,0]=F[l,k,0]=Q[i]/2;F[j,k,1:]=blocks[i]/2;F[l,k,1:]=-blocks[i]/2
    for i in active:
        h=np.einsum('ai,mkij,jb->mkab',V[i].conj().T,F[i],V[i])
        H=np.einsum('mkjj,ab->mkab',F[i],np.eye(2))/12-h
        v0=(H[:,:,0,0].real+H[:,:,1,1].real)/2
        v1=H[:,:,0,1].real;v2=H[:,:,0,1].imag;v3=(H[:,:,0,0].real-H[:,:,1,1].real)/2
        rhs=cp.sum(cp.multiply(v0,t))-s
        constraints.append(cp.norm(cp.hstack([cp.sum(cp.multiply(a,t)) for a in (v1,v2,v3)]))<=rhs)
    cp.Problem(cp.Maximize(s),constraints).solve(solver='CLARABEL')
    print(case['name'],M,'float static-axis margin',s.value,flush=True)
    if s.value<1e-8:return None
    t=t.value;selected=[]
    # Remove tiny blocks and regularize to make every plane test strict.
    for row,(i,j,l) in zip(t,keys):
        a,b=row[0],row[1:];A=round(a*GRID)
        if A<=10000:continue
        # Encode normalized first effect; the exact checker projects onto Q_i,
        # fixes trace and then multiplies by the mass A.
        x=(Q[i]+(.99999/max(a,np.linalg.norm(b)))*np.einsum('k,kmn->mn',b,blocks[i]))/2
        selected.append(dict(labels=[i,j,l],a=A,m=np.stack((np.rint(x.real*GRID),np.rint(x.imag*GRID)),axis=-1).astype('int64').tolist()))
    effects=np.zeros_like(P)
    mass=sum(g['a'] for g in selected)
    mindet=1.
    for block in selected:
        i,j,l=block['labels'];a=block['a']/mass
        mindet=min(mindet,abs(np.linalg.det(r[[i,j,l]])))
        enc=np.array(block['m']);x=(enc[:,:,0]+1j*enc[:,:,1])/GRID
        x=Q[i]@x@Q[i];x+=(1-x.trace())*Q[i]/2
        for label,effect in ((i,P[i]),(j,x),(l,Q[i]-x)):
            effects[label]+=a*effect
    ratios=[np.linalg.eigvalsh(V[i].conj().T@E@V[i])[-1]/E.trace().real for i,E in enumerate(effects) if E.trace().real>0]
    maxrad=min((1/12-max(ratios))/2,2*mindet/(3*np.sqrt(6)))
    rad=int(.9*maxrad*10**6)
    if rad<1: print('Too small: ',maxrad,flush=True);return None
    w=np.array(case['weights']);ev=np.linalg.eigvalsh(np.einsum('i,ijk->jk',w/w.sum(),P))
    if ev[0]-ev[-1]/2<=1e-8:
        sys.path.insert(0,str(ROOT.parent/'qutrit-dual-game-k7'))
        from kappa import kappa_star
        _,alt=kappa_star(r);alt=np.maximum(alt,0);alt/=alt.sum()
        nev=np.linalg.eigvalsh(np.einsum('i,ijk->jk',alt,P))
        if nev[0]-nev[-1]/2>ev[0]-ev[-1]/2:w,ev=alt,nev
    record=dict(name=case['name'],grid=GRID,r=case['r'],weights=w.tolist(),blocks=selected,radius_numerator=rad,radius_denominator=10**6)
    if ev[0]-ev[-1]/2>1e-8:record['conditioning_m']=round((ev[0]+ev[-1]/2)*.5*1e10)
    if 'integer_rays' in case:record['integer_rays']=case['integer_rays']
    return record
def main():
    if len(sys.argv)>1:
        cases=json.loads(Path(sys.argv[1]).read_text()); output=Path(sys.argv[2])
    else:
        d=json.loads((OLD/'quadratic-test.json').read_text());cases=[row['geometry'] for row in d.values()];output=ROOT/'fixed_records.json'
    result=[]
    for c in cases:
        got=fit(c)
        if got:result.append(got)
    output.write_text(json.dumps(result,separators=(',',':')))
if __name__=='__main__':main()
