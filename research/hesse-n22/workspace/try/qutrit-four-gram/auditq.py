"""Cross-check four-label identities by direct arithmetic over Gaussian rationals."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verifyq import *
import audit3 as a3
from audit3 import frame,padded,C,dot,prod,deepcopy,evaluate
from itertools import product,permutations,combinations
def chain(x,V):return prod((dot(V[i//4],V[i%4]) for i in x),start=C(1))
def bilinear(m,V,L,R):
    a,b,x=m
    return chain(x,V)*(dot(L,R) if a<0 else dot(L,V[a])*dot(V[b],R))
def ev(m,V,L):
    return bilinear(m,V,L,L).a
def trace(m,V):
    a,b,x=m
    return (chain(x,V)*(3 if a<0 else dot(V[b],V[a]))).a
def cross(x,y):
    return [(x[i]*y[j]+(-x[j])*y[i]).conj() for i,j in [(1,2),(2,0),(0,1)]]
def geometry():
    V,p,B,s=frame()
    V=[V[i] for i in (0,1,3,7)]
    ix4=list(range(4));e=[[C(int(i==j)) for j in base] for i in base]
    count=0
    for d in (2,3):
        for J,K in product(combinations(ix4,d),repeat=2):
            for x,y in product(e,repeat=2):
                v=sum(z*bilinear(t,V,x,y) for z,t in four.adj(J,K))
                if d==2:
                    v+=-dot(x,cross(*(V[i] for i in J)))*dot(cross(*(V[i] for i in K)),y)
                assert v.real()==0;count+=1
    assert sum(z*chain(t,V) for z,t in four.detterms(ix4,ix4)).real()==0
    print('matrix and determinant identities',count+1,flush=True)
def orbits(data):
    _,_,alpha,lo,hi=config(data)
    V,p,B,s=frame()
    ix=(0,1,3,7)
    def vals(p):
        return [p[i] for i in ix]
    V,B,s=map(vals,[V,B,s]);s=[q/sum(s)*4 for q in s]
    target=B[-1]
    def rel(r):return [V[i] for i in r]
    count=0
    for m in [(1,2,(4,3,14)),(0,0,(6,11,13)),(-1,-1,(1,6,11,12)),(1,1,())]:
        four.occurs(m)
        for t in (['T','S','B'] if m[0]>=0 else ['T','S','B','R','L','H']):
            C0={};four.emit(C0,t,m,1,alpha,lo,hi)
            raw=0;direct=0
            for r in four.P4:
                W=rel(r);i,j=r[:2]
                z=trace(m,W)
                raw+=sum(u*ev(q[1:],W,B[i])*s[i] if q[0]==0 else u*trace(q[1:],W)/3 for q,u in C0.items() if q[0] in (0,3))
                y=ev(m,W,B[i])
                if t=='T':direct+=s[i]*(y-alpha*z)
                if t=='S':direct+=s[i]*y
                if t=='B':direct+=s[i]*((1-2*alpha)*z-y)+s[j]*(ev(m,W,B[j])-alpha*z)
                if t=='R':direct+=y*(s[i]-s[j]*alpha/(1-2*alpha))
                if t=='L':direct+=y*(s[i]-lo)
                if t=='H':direct+=y*(hi-s[i])
            assert raw==direct;count+=1
            if t!='T':continue
            u,b=F(0),F(0)
            for r in permutations(base):
                W=rel((*r,3))
                v=trace(m,W)
                b+=v*(2 if r[0]==0 else -1)
                u+=ev(m,W,target)-v/3
            def evalgroup(k):
                return sum(z*ev(h[1:],rel(r),target) for r in four.S4[k] for h,z in C0.items() if h[0]==k)
            assert u==evalgroup(1) and b==evalgroup(2)
            count+=2
    print('orbit tests',count,flush=True)
def transfer_tests(data):
    V,p,B,s=frame();u=[9*q for q in p]
    M=sum(t*q for t,q in zip(s,p));s=[t/M for t in s];n=0
    for key,z,r in read_terms(data):
        k,*m=key
        j=[(n+f)%9 for f in (0,2,4)]
        W=[V[i] for i in j]
        x=F(0)
        for i in range(9):
            if i in j:continue
            g=list(j);g.insert(z,i);L=[V[l] for l in g]
            x+=u[i]*(s[g[0]]*ev(m,L,B[g[0]]) if not k else trace(m,L)/3)
        x*=prod(u[i] for i in j)
        h=[dot(W[a],W[b]) for a,b in [(0,1),(1,0),(1,2),(2,1),(2,0),(0,2)]]
        c=[(s[i],[dot(B[i],v) for v in W]) for i in j]
        y=0
        for e,a,H in collapse.contract(key,z):
            b=box()
            if a==3:b[1]=H.c
            else:b[0][1][a]=H
            y+=evaluate(b,c,h)*prod(u[o]**f for o,f in zip(j,e))
        assert x==y,(key,x,y)
        n+=1
    print('contracted entries',n,flush=True)
def mutate(data):
    for k,i in [('gram4',0),('gram4',-1),('gram',0),('z',-1),('transfer',0),('zero',0)]:
        a=deepcopy(data)
        if k=='transfer':a[k][i][-1]+=15*a['scale']
        else:a[k][i]=-100*a['scale']
        try:assert net(a)>0
        except AssertionError:print('rejected mutation',k,i,flush=True)
        else:raise AssertionError
if __name__=='__main__':
    data=load(sys.argv[1])
    geometry();orbits(data);transfer_tests(data)
    a3.base3=base3
    a3.check_frame(data,frame);a3.check_frame(data,padded)
    mutate(data)
