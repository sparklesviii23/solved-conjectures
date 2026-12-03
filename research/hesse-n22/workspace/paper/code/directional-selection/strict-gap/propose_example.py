"""Create upper-roof proposals; check_qutrit.py verifies them using only rationals."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
import json
from pathlib import Path
import numpy as np
from check_qutrit import I, projector

def mul(z,w):
    a,b=z; c,d=w
    return a*c-b*d,a*d+b*c

def sub(z,w):
    return z[0]-w[0],z[1]-w[1]

def conj(z):
    return z[0],-z[1]

def make_orthogonal(columns):
    a,b=[[(int(round(10**9*z.real)),int(round(10**9*z.imag))) for z in v] for v in columns[:,:2].T]
    scale=sum(x*x+y*y for x,y in a)
    prod=[mul(conj(x),y) for x,y in zip(a,b)]
    dot=tuple(map(sum,zip(*prod)))
    b=[sub((scale*x,scale*y),mul(z,dot)) for z,(x,y) in zip(a,b)]
    c=[conj(sub(mul(a[j],b[k]),mul(a[k],b[j]))) for j,k in ((1,2),(2,0),(0,1))]
    return [a,b,c]

def record():
    numer,denom=1732050807569,10**12
    length=denom**2+numer**2
    x,y=denom**2-numer**2,2*numer*denom
    rays=[]
    for turn in range(3):
        for z in ((length,0),(x,y),(x,-y)):
            vector=[(0,0),(length,0),(-z[0],-z[1])]
            rays.append(vector[turn:]+vector[:turn])
    co=F(x,length)
    weights=[-co/(1-co),1/(2*(1-co)),1/(2*(1-co))]*3
    costs=[[str(a-b) for a,b in zip(I,projector(ray))] for ray in rays]
    vectors=np.array([[complex(a,b) for a,b in row] for row in rays])
    vectors/=np.linalg.norm(vectors,axis=1)[:,None]
    projs=[np.outer(row,row.conj()) for row in vectors]
    results=[]
    best=-1
    for slots in combinations_with_replacement(range(9),3):
        eig,vec=np.linalg.eigh(sum(projs[i] for i in slots))
        lam=np.sqrt(np.maximum(eig,0)+1e-12)
        inv=(vec*(1/lam))@vec.conj().T
        k=max(np.trace(projs[i]@inv).real for i in slots)
        z=k*((vec*lam)@vec.conj().T)+1e-9*np.eye(3)
        major=np.eye(3)-z
        coords=list(major.diagonal().real)
        for i,j in ((0,1),(0,2),(1,2)):
            coords.extend((major[i,j].real,major[i,j].imag))
        results.append({'labels':slots,'Y':[str(F(int(round(f*10**12)),10**12)) for f in coords],'t':[0,0,0]})
        cols=vectors[list(slots)].T
        l,_,r=np.linalg.svd(cols)
        onb=l@r
        score=sum(abs(np.vdot(cols[:,j],onb[:,j]))**2 for j in range(3))
        if score>best:
            best=score
            basis={'labels':slots,'columns':make_orthogonal(onb),'trial':'7931284/10000000',
                   'hesse_clearance':'6/1000000000000000'}
    return {'upper_trial':'79312843/100000000','check_generic':True,'rays':rays,
            'contact_weights':list(map(str,weights)),'costs':costs,'upper_certificates':results,'basis_check':basis}

if __name__=='__main__':
    Path(__file__).with_name('rational_hesse.json').write_text(json.dumps(record(),separators=(',',':'))+'\n')
