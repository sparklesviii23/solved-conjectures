"""Standard-library verifier of shifted bounds with binary and capacity multipliers."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'qutrit-anchor-lift'))
from region import *
def slacks(l,p,s,x,y,z):
    a=s*y
    K=(10*s-1)/12
    J=(10-s)/12
    B=[K-a,J-z,(1-x)*(1-s+K)+a-z,(1-x)*(s-1+J)+z-a]
    for r in [F(1,3),F(2,3),F(1)]:
        B.extend([K*(1-(2*r-r*r)*x)+r*r*x*z-a,J*(1-(2*r-r*r)*x)+r*r*x*a-z])
    out=[]
    for q in (p,F(1,3)-p):
        for f in (x,1-x):
            out.extend(b*q*f for b in B)
    g=(1-3*l)*(1-3*p)-9*l*p*x
    for f in (x,1-x):
        out.extend(g*f*b for b in (s-1,10-s,a,(1-x)*s-a,z,1-x-z))
    return out
def fast_inequalities(obj,l,depth):
    assert obj.v==F(3,4) and obj.d==obj.h==2
    prev=iter(inequalities(obj,depth))
    for p,s,e,g in product([F(0),F(1,3)],[F(1),obj.R],[0,1],[0,1]):
        values=[]
        for i in range(5):
            x=F(i,4);y=e*(1-x);z=g*(1-x)
            values.append(slacks(l,p,s,x,y,z))
        tabs=[list(pieces(controls(list(a)),depth)) for a in zip(*values)]
        for block in zip(*tabs):
            for r in zip(*block):
                b=next(prev)
                yield list(b[:4])+list(r)+list(b[4:])
    assert next(prev,None) is None
def check_row(data,rec,depth=1):
    obj=Change(data)
    box=list(map(F,rec['box']));al,ah,tl,th=box
    allowance=obj.budget(al,ah,tl,th)
    net=[]
    count=0
    ineq=list(fast_inequalities(obj,al,depth))
    for (u,C),f in zip(linear(obj,box),rec['lower'],strict=True):
        f=list(map(F,f))
        assert min(f[4:])>=0
        for w in ineq:
            assert dot(w[:-5],f)<=dot(w[-5:],u)-(1-al)*u[-1]
            count+=1
        L=min(dot(f[:4],[1-a,T-a,F(1,3)-a,F(1,3)]) for a,T in product([al,ah],[tl,th]))
        net.append(C+81*L-allowance)
    print('anchor',al,ah,'total',tl,th,'margin',min(net),'decimal',float(min(net)),'checks',count,flush=True)
    assert min(net)>0
    return count
if __name__=='__main__':
    check_row(load(sys.argv[1]),json.loads(Path(sys.argv[2]).read_text()))
