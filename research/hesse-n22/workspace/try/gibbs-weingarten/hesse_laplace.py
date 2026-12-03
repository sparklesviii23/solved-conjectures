"""Exact U(3) Hesse Laplace and derivative via conditional sphere moments."""
import itertools
from math import factorial
from fractions import Fraction as F
from collections import Counter
from design_caps import interval, exp_tail

def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    x,y=a; u,v=b
    return (x*u-y*v,x*v+y*u-y*v)
def conj(a): return (a[0]-a[1],-a[1])
def minor(A,i,j):
    r,s=[k for k in range(3) if k!=i]
    u,v=[k for k in range(3) if k!=j]
    a=sub(mul(A[r][u],A[s][v]),mul(A[r][v],A[s][u]))
    return neg(a) if (i+j)%2 else a

def denominators():
    rays=[]
    for shift in range(3):
        for w in ((1,0),(0,1),(-1,-1)):
            a=[(0,0),(1,0),neg(w)]
            a=a[shift:]+a[:shift]
            rays.append([[mul(x,conj(y)) for y in a] for x in a])
    # Weyl covariance fixes the last label. Verify all 729 label counts.
    def difference(a,b):
        return [[sub(x,y) for x,y in zip(row,other)] for row,other in zip(a,b)]
    diffs=[[difference(a,b) for b in rays] for a in rays]
    counts=Counter()
    for i,j,k in itertools.product(range(9),repeat=3):
        H,K=diffs[i][k],diffs[j][k]
        L=[[minor(K,b,a) for b in range(3)] for a in range(3)]
        entries=[[[(int(a==b),0),neg(H[a][b]),neg(K[a][b]),neg(L[a][b])] for b in range(3)] for a in range(3)]
        out={}
        for perm in itertools.permutations(range(3)):
            odd=sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))%2
            cols=[[ (t,q) for t,q in enumerate(entries[i][p]) if q!=(0,0)] for i,p in enumerate(perm)]
            for ((s,u),(t,v),(w,z)) in itertools.product(*cols):
                idx=tuple((s,t,w).count(n) for n in (1,2,3))
                value=mul(mul(u,v),z)
                out[idx]=add(out.get(idx,(0,0)),neg(value) if odd else value)
        assert out.pop((0,0,0))==(1,0) and all(im==0 for re,im in out.values())
        counts[tuple(sorted((a,b,c,-re) for (a,b,c),(re,_) in out.items() if re))]+=1
    return counts

from functools import lru_cache

@lru_cache(None)
def moment_classes(N):
    fact=[factorial(i) for i in range(N+3)]
    classes=[]
    for terms,count in denominators().items():
        numerators=[0]*(N+1)
        tab={}
        for r in range(N//2+1):
            for l in range(N-2*r+1):
                b=l+2*r
                signed=(-1)**(r+l)*2*fact[l+r]
                for m in range(N-b+1):
                    val=1 if not (r or l or m) else sum(w*tab.get((m-i,l-j,r-k),0) for i,j,k,w in terms)
                    tab[m,l,r]=val
                    if val:
                        n=m+b
                        numerators[n]+=signed*val*(fact[n+1]//fact[b+1])*(fact[n+2]//fact[n-r+2])
        classes.append((count, [F(x,fact[n+1]*fact[n+2]) for n,x in enumerate(numerators)]))
    return classes

def moments(N):
    classes=moment_classes(N)
    ans=[sum(w*row[n] for w,row in classes)/729 for n in range(N+1)]
    assert ans[:3]==[1,0,F(1,3)]  # Var of 2(sum X-1) = 2/3
    return ans

def calculate(N=112):
    coeff=moments(N); results={}
    for beta in (1,2,4,8,16,32):
        lam=F(beta,4)
        base=sum(x*lam**j for j,x in enumerate(coeff))
        der=sum(j*x*lam**(j-1)/4 for j,x in enumerate(coeff) if j)
        err=exp_tail(F(beta),N)
        derr=exp_tail(F(beta),N-1)
        assert 0<err<base and 0<der-derr
        results[beta]=(base-err,base+err,(der-derr)/(base+err),(der+derr)/(base-err))
    return results

if __name__=='__main__':
    import math
    for b,(l,h,dl,dh) in calculate().items():
        print(b,math.log(l)/b,math.log(h)/b,float(dl),float(dh))

def verify():
    grid=10**12
    levels=(21280434852,43380307171,89455119783,183551446055,339500803705,498627616080)
    derivatives=(42990702481,88313332921,183394400894,367327639476,587685428600,698141692935)
    for (beta,(lo,hi,dl,dh)),z,y in zip(calculate().items(),levels,derivatives):
        assert interval(F(beta*z,grid))[1]<lo<=hi<interval(F(beta*(z+1),grid))[0]
        assert F(y,grid)<dl<=dh<F(y+1,grid)
    # Each ordered triple has the same exp(-beta v) factor. The full
    # log derivative is a positive mixture of the class log derivatives.
    for count,row in moment_classes(112):
        assert count>0
        for beta in (1,2,4,8,16,32):
            lam=F(beta,4)
            val=sum(x*lam**j for j,x in enumerate(row))
            slope=sum(j*x*lam**(j-1)/4 for j,x in enumerate(row) if j)
            lo=val-exp_tail(F(beta),112)
            hi=val+exp_tail(F(beta),112)
            dupper=slope+exp_tail(F(beta),111)
            assert lo>0 and hi<interval(F(beta)*F(515,1000))[0]
            assert dupper < F(699,1000)*lo
            if beta<=16: assert dupper < F(602,1000)*lo
    # Monotonicity of the average tilted score upgrades adjacent integer
    # tests to a first integer beta for the uniform prior on this contact.
    extra=moments(164)
    for beta,target,above in ((25,F('0.670825'),False),(26,F('0.670825'),True),
                              (69,F(3,4),False),(70,F(3,4),True)):
        lam=F(beta,4)
        val=grad=F(0)
        for coefficient in reversed(extra):
            grad=grad*lam+val
            val=val*lam+coefficient
        err=exp_tail(F(beta),164)
        grad_err=exp_tail(F(beta),163)
        if above:
            assert grad/4-grad_err > target*(val+err)
        else:
            assert grad/4+grad_err < target*(val-err)
    return dict(scale=grid,partition_thresholds=levels,derivative_thresholds=derivatives)
