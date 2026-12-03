"""Exact ordered-switch proof with separate rank tilts and Parseval caps."""
import sys
from pathlib import Path
if __name__ == '__main__':
    sys.path.insert(0, str(Path(__file__).resolve().parent))
from fractions import Fraction as F
from ranked_gain import constants
import json
from pathlib import Path

def verify(d):
    v,e=F(d['v']),F(d['eps'])
    L,D,H=(list(map(F,d[k])) for k in ('L','D','H'))
    tau=list(map(F,d['tau']))
    split=len(tau)==10
    assert len(tau) in (9,10) and len(d['slopes'])==len(tau)
    assert 0<v<1 and e>0 and all(len(z)==9 for z in (L,D,H))
    for j in range(9):
        x=e-L[j]
        assert 0<=x<=e and D[j]>=x and H[j]>=x and (D[j]-x)*(H[j]-x)>=x*x
    assert L[0]==e and D[0]==H[0]==0
    K=(2+v)/3;R=3/(1-v)-2
    w,u,A,B=constants()
    count=0;margin=F(1)
    for branch in range(len(tau)):
        k=branch%9
        cap=tau[branch];assert cap>=0
        bias=cap-e
        slopes=list(map(F,d['slopes'][branch]))
        for j in range(9):
            line=0 if j==8 else (-v*D[j] if j<k else v*L[j]) if k else v*(L[j]+D[j])
            xterm=0 if j==8 else (K*(R-1)*D[j] if j<k else 0) if k else v*H[j]
            if split and not k:
                if branch==0:
                    line=0 if j in (0,8) else v*(L[j]+D[j])
                    xterm=0
                else:
                    line=0 if j==8 else v*L[j]
                    xterm=0 if j in (0,8) else v*(D[j]+H[j])
            exact=line+(xterm-cap if j==0 else max(0,xterm-cap))
            assert slopes[j]>=exact
        a=sum(slopes[:k])/k if k else 0;b=sum(slopes[k:])/(9-k)
        vh=sum((x-a)**2 for x in slopes[:k]);vl=sum((x-b)**2 for x in slopes[k:])
        def gain(z):
            p=z/k if k else 0;r=(1-z)/(9-k);s=1+(R-1)*z
            G=(w-v+3*u*v*(z*p+(1-z)*r))*s+v*(R*z*(A*p*p+B*p)+(1-z)*(A*r*r+B*r))
            return G-bias-3*(a*z+b*(1-z))
        stack=[(max(F(0),1-F(9-k,3)),min(F(1),F(k,3)),0)]
        while stack:
            x,y,depth=stack.pop();h=(y-x)/3
            p=x/k if k else 0;r=(1-y)/(9-k);s=1+(R-1)*x
            loss=9/(4*v)*(vh/(R*(B+2*A*p)+3*u*s)+vl/(B+2*A*r+3*u*s))
            f0,f1,f2,f3=(gain(x+i*h) for i in range(4))
            l=27*f1-8*f0-f3;m=27*f2-f0-8*f3
            low=min(f0,(2*l-m)/18,(2*m-l)/18,f3)-loss
            if low>0:
                count+=1;margin=min(margin,low)
            else:
                assert depth<52
                z=(x+y)/2;stack.extend(((x,z,depth+1),(z,y,depth+1)))
    return count,margin
if __name__=='__main__':
    d=json.loads(Path(__file__).with_name('ordered_pivots.json').read_text())
    print(d['v'],verify(d))
