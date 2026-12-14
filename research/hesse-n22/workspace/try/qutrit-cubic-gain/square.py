"""Bernstein certificate including the unique stationary zero."""
from pathlib import Path
import runpy
if not __debug__: raise RuntimeError("Assertions required")
lib=runpy.run_path(str(Path(__file__).resolve().parents[1]/'qutrit-polar-conditional-variance/verify.py'))
P,F,S,T,bern,split,convex=[lib[k] for k in ('P','F','S','T','bern','split','convex')]
def verify(c=F('1.175'),r=F('.15'),verbose=True):
    x=P({(1,0):(S,S)})
    y=P({(0,1):(S,S)})
    U=3+6*x
    K=9*x**4*y**2
    s=6*x**2*y-U*(U-6)/4
    m=1/(T-2)
    a=T*(T-6)*m/3
    assert a.interval()[0]>78985*S//100000 and m.interval()[0]>17364*S//100000
    W=K-U*F(3,8)
    f=U*K*(U-T)-a*U*W+U**2*(m*s+s**2/25)-c*(W-r*U*s)**2
    x0=(T-3)/6
    y0=T*(T-6)/(24*x0**2)
    X,Y=x0.interval(),y0.interval()
    stack=[(bern(f),bern(f,-1),0,0,0)]
    count=deep=hess=0
    while stack:
        A,B,i,j,level=stack.pop()
        count+=1
        deep=max(level,deep)
        if min(map(min,A))>=0: continue
        if min(map(min,B))>0:
            raise ValueError(('negative box',i,j,level))
        nx=1<<((level+1)//2)
        ny=1<<(level//2)
        if (i*S<=X[0]*nx<=X[1]*nx<=(i+1)*S and j*S<=Y[0]*ny<=Y[1]*ny<=(j+1)*S
             and convex(A,B)):
            hess+=1
            continue
        if level>=55 or count>100000:
            raise ArithmeticError(('unresolved',i,j,level))
        ax=level%2
        for bit,(H,J) in enumerate(zip(split(A,ax),split(B,ax))):
            stack.append((H,J,i if ax else 2*i+bit,2*j+bit if ax else j,level+1))
    assert hess==1
    if verbose: print("square",c,r,"boxes",count,"depth",deep,"Hessian",hess)
if __name__=="__main__":
    verify()
