"""Independent checks for conditional squares, transfers, and frame cancellations."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verifyk import *
import auditq as aq
from auditq import chain,ev,cross,prod,dot,frame,padded,C,permutations,deepcopy,evaluate
def feature(k,g,X,y):
    idx,x=g
    z=chain(x,X)
    if k=='sca':return z
    if k=='col':return z*dot(y,X[idx[0]])
    assert k=='nor'
    return z*dot(y,cross(*(X[i] for i in idx)))
def test_pair(k,e,v,w,V,u,y):
    def combined(X):
        return sum(s*feature(k,g,X,y) for s,g in [(2,v),(-3,w)])
    f=[C(0),C(0)]+[combined(V[:2]+[z]) for z in V[2:]]
    if e:
        b=[sum(q*z*x[j].conj() for q,z,x in zip(u,f,V))*F(1,3) for j in base]
        exact=sum(q*dot([z+(-sum(a*l for a,l in zip(b,x)))],[z+(-sum(a*l for a,l in zip(b,x)))]).real() for q,z,x in zip(u,f,V))
    else:
        z=sum(q*x for q,x in zip(u,f))
        exact=(z*z.conj()).real()
    assert exact>=0
    coeff=F(-1,3) if e else 1
    val=F(0)
    for r,a,b in [(4,v,v),(9,w,w),(-12,v,w)]:
        for i in range(2,9):
            X=V[:2]+[V[i]]
            val+=r*(u[i]**2*coeff+u[i]*e)*sum(s*ev(m,X,y) for s,m in four.pair(k,a,b))
            for j in range(2,9):
                if i==j:continue
                Y=X+[V[j]]
                for s,(p,q,x) in four.pair(k,a,lift(b)):
                    g=(p,q,x+((11,) if e else ()))
                    val+=r*u[i]*u[j]*coeff*s*ev(g,Y,y)
    assert exact==val,(exact,val)
def test_diag(mode,k,e,v,w,V,u,B,s,al):
    r=F(-1,3) if e else 1
    D={}
    for c,m in four.pair(k,v,w):
        four.push(D,(mode,(1,1,2),m),r*c)
        if e:four.push(D,(mode,(1,1,1),m),c)
    A0={a:box() for a in E}
    add_diag(A0,D,al)
    total=F(0);direct=F(0)
    for p in perms:
        i,j,h=p
        X=[V[l] for l in p]
        def y(b):
            return (feature(k,v,X,b)*feature(k,w,X,b).conj()).a
        z=sum(y([C(int(t==m)) for t in base]) for m in base)
        if mode=='S':loss=s[i]*y(B[i])
        if mode=='B':loss=s[i]*((1-2*al)*z-y(B[i]))+s[j]*(y(B[j])-al*z)
        if mode=='R':loss=(s[i]-s[j]*al/(1-2*al))*y(B[i])
        direct+=u[i]*u[j]*(u[h]*e+r*u[h]**2)*loss
        a=[(s[l],[dot(B[l],x) for x in X]) for l in p]
        b=[dot(X[l],X[m]) for l,m in [(0,1),(1,0),(1,2),(2,1),(2,0),(0,2)]]
        for ex in [(2,1,1),(1,1,1)]:
            if p==min(tuple(p[t] for t in q) for q in group(ex)):
                total+=evaluate(A0[ex],a,b)*prod(u[o]**n for o,n in zip(p,ex))
    assert total==direct,(mode,k,e,total,direct)
def tests(d,alpha):
    num=0;seen=set()
    for data in (frame,padded):
        V,p,B,s=data()
        a=[0,3,7,2,1,4,5,6,8]
        V,p,B,s=([b[i] for i in a] for b in (V,p,B,s))
        u=[9*x for x in p]
        for mode,k,e,g in kernel_lists(d):
            v,w=g[-1],g[len(g)//2]
            test_diag(mode,k,e,v,w,V,u,B,s,alpha);num+=1
            if (data,k,e) in seen:continue
            if len(g)<3:continue
            seen.add((data,k,e))
            test_pair(k,e,v,w,V,u,B[-1])
    print('direct square checks',len(seen),'diagonal orbit checks',num,flush=True)
    assert len(seen)==12
def mutate(data):
    for k,i in [('kernel',0),('kernel',-1),('minor',0),('gram4',0),('gram',0),('z',-1),('transfer',0),('zero',0)]:
        a=deepcopy(data)
        if k=='transfer':a[k][i][-1]+=15*a['scale']
        else:a[k][i]=-100*a['scale']
        try:assert netk(a)>0
        except AssertionError:print('rejected mutation',k,i,flush=True)
        else:raise AssertionError
if __name__=='__main__':
    if len(sys.argv)==1:tests(4,F(1,12))
    else:
        data=load(sys.argv[1])
        d,alpha,lo,hi=plain(data)
        tests(d,alpha)
        aq.read_terms=reads
        aq.geometry();aq.orbits(data);aq.transfer_tests(data)
        aq.a3.base3=base3
        aq.a3.check_frame(data,frame);aq.a3.check_frame(data,padded)
        mutate(data)
