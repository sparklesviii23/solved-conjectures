"""Finite exact dual bound for this specific ternary-average proof on Hesse."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import minors

def solve(mat, rhs):
    rows=[r+[x] for r,x in zip(mat,rhs)]
    for i in range(len(rows)):
        j=next(j for j in range(i,len(rows)) if rows[j][i])
        rows[i],rows[j]=rows[j],rows[i]
        x=rows[i][i];rows[i]=[v/x for v in rows[i]]
        for j in range(len(rows)):
            if i!=j:
                q=rows[j][i]
                rows[j]=[a-q*b for a,b in zip(rows[j],rows[i])]
    return [r[-1] for r in rows]

def rayleigh(test,par):
    family,t,ray,sign,z=test
    if family==0:
        sq=sum(x*x for x in ray)
        r=F(ray[0]**2,sq)
        s=F(ray[1]**2,sq-ray[0]**2) if sq>ray[0]**2 else F(0)
        t=F(t,1000)
        _,_,_,di,of,_,_=minors(par,t,r,s,F(sign))
        val=sum(x*n*n for x,n in zip(di,z))
        for k,(i,j) in enumerate(combinations(range(3),2)):
            val+=2*(of[k][0]+of[k][1]*(2*sign-1))*ray[i]*ray[j]*z[i]*z[j]/sq
        return val/sum(n*n for n in z)
    _,_,_,di,of,h,_=minors(par,F(1),F(1,4),F(0),F(1))
    n=z[0]**2+z[1]**2+3*z[2]**2
    x=(di[0]*z[0]**2+di[1]*z[1]**2+3*di[2]*z[2]**2+F(3,2)*of[1][0]*z[0]*z[2])/n
    return x-par[10] if family==1 else 3*h-x-par[11]

def verify():
    data=json.loads(Path(__file__).with_name('ceiling_data.json').read_text())
    v=F(data['v'])
    zero=[F(0)]*12
    cuts=[];const=[]
    for test in data['tests']:
        b=rayleigh(test,zero);const.append(b)
        cuts.append([b-rayleigh(test,[F(k==j) for k in range(12)]) for j in range(12)])
    h=[F(2),F(8,9),0,0,0,0,0,F(4,3),0,0,0,0]
    raw=[0,0,F(2,3),F(-4,9),F(2,9),0,F(2,3),0,0,0,F(8,27)*v,F(8,27)*v]
    obj=[x+v*y/27 for x,y in zip(raw,h)]
    weights=solve([list(r) for r in zip(*cuts)],obj)
    assert min(weights)>0
    assert all(sum(u*row[i] for u,row in zip(weights,cuts))==obj[i] for i in range(12))
    ceiling=v/81+sum(a*b for a,b in zip(weights,const))
    assert ceiling<v
    print(f'At visibility {v}, the residual-average witness score for all ten-parameter rules on Hesse is < -{int((v-ceiling)*10**8)}/10^8.')
if __name__=='__main__':verify()
