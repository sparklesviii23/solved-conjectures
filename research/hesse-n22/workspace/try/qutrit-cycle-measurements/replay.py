"""Exact regular cycle theorem. Primary verifier."""
from pathlib import Path
import math,sys,json,gzip,functools
from fractions import Fraction as Q
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here),str(here.parent/'qutrit-path-measurements')]
from mesh import roots,vertices,extreme
from check import rule,sqrt_down,amplitude
from center import C,V,central
from linsolve import solve
assert __debug__
W=Q(79313,100000)
COS=Q('.93969262078')
assert COS<C.bounds()[0] and W>V.bounds()[1]
def flat(D,L):
    assert len(D)==3 and len(L)==3 and min(L)>=0
    assert all(len(r)==3 and min(r)>=0 for r in D)
    assert all(sum(a)==1 for a in zip(*D))
    return (Q(1),*D[0],*D[1],*L)
@functools.lru_cache(None)
def decode(t):
    if type(t)==int:
        assert -3<=t<=-1
        return tuple(Q(-int(i==10+t)) for i in range(10))
    k,*params=t
    assert all(type(a)==int for a in params)
    if k=='P':
        i,j,*raw=params
        assert i in range(3) and j in range(2)
        z=rule(tuple(raw))
        p,q=z[1:4],z[4:7]
        L=list(z[7:])+[Q(0)]
        if j:p,q=q[::-1],p[::-1];L[0],L[1]=L[1],L[0]
        D=[p,q,tuple(1-x-y for x,y in zip(p,q))]
        D=[[D[(s-i)%3][(a-i)%3] for a in range(3)] for s in range(3)]
        return flat(D,[L[(s-i)%3] for s in range(3)])
    if k=='D':
        g,h,d,*u=params
        assert g!=h and {g,h}<={0,1,2}
        assert d>0 and len(u)==3 and min(u)>=0 and sum(u)==d
        p=[Q(x,d) for x in u]
        D=[[Q(0)]*3 for j in range(3)]
        D[h]=p;D[g]=[1-q for q in p]
        L=[Q(0)]*3
        L[g]=amplitude(2,D[g][g:]+D[g][:g])
        L[h]=sqrt_down(p[h]*p[(h+1)%3])
        return flat(D,L)
    assert k=='R'
    x,y,z,w=params
    v=w*w+x*x+y*y+z*z
    assert v>0
    U=[[v-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],
       [2*(x*y+z*w),v-2*(x*x+z*z),2*(y*z-x*w)],
       [2*(x*z-y*w),2*(y*z+x*w),v-2*(x*x+y*y)]]
    assert all(sum(a*b for a,b in zip(u,t))==v*v*int(i==j) for i,u in enumerate(U) for j,t in enumerate(U))
    D=[[Q(a*a,v*v) for a in row] for row in U]
    return flat(D,[COS*Q(abs(u[i]*u[(i+1)%3]),v*v) for i,u in enumerate(U)])
def system(x,f,items):
    D=[[Q(0)]*3 for i in range(3)]
    for i in range(3):
        D[i][i]=x[i];D[i][(i+1)%3]=1-x[(i+1)%3]
    b=flat([[sum(r)/3]*3 for r in D],[0]*3)
    a=flat(D,f)
    assert 0<len(items)<10
    M=[decode(tuple(t) if type(t)==list else t) for t in items]
    return M+[tuple(c-e for c,e in zip(b,a))],b
def check(data):
    s=[Q(t) for t in data['seq']]
    assert s[0]==1 and s==sorted(set(s)) and len(s)>1
    s=roots(s)
    pts=vertices([a*b for a,b in zip(s,s[1:])])
    assert len(pts)==len(data['cases']) and len(pts)>0
    small=[];n=0
    for j,(x,items) in enumerate(zip(pts,data['cases'])):
        f=extreme(x,s)
        if not items:
            assert all(Q('.42')<=a<=Q('.58') for a in x)
            assert all(2*z<=x[i]+1-x[(i+1)%3] for i,z in enumerate(f))
            n+=1
            continue
        try:
            M,b=system(x,f,items)
            a=solve(M,b)
            assert min(a)>=0 and a[-1]>=W
            small.append((a[-1],x))
        except Exception:
            print("rejected",j,x)
            raise
    print('PASS representatives',len(pts),'central',n,'LP',len(small),'records',decode.cache_info().currsize)
    v,x=min(small)
    print('floor at 1e-10',int(v*10**10),'at',*x)
if __name__=="__main__":
    central()
    with gzip.open(sys.argv[1] if len(sys.argv)>1 else 'cycle.gz','rt') as f:check(json.load(f))
