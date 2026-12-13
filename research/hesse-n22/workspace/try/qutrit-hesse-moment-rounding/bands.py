"""Use the interval Bernstein primitives of the conditional variance proof."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'qutrit-polar-conditional-variance'))
from verify import F,S,P,T,bern,split,convex,x0,w0
def check(test,guards,center=False):
    tabs=[bern(test)]+[bern(t) for t in guards]+([bern(test,-1)] if center else [])
    stack=[(tabs,0,0,0)]
    count=deep=hess=0
    while stack:
        d,i,j,level=stack.pop()
        count+=1; deep=max(deep,level)
        if min(map(min,d[0]))>=0 or any(min(map(min,a))>0 for a in d[1:1+len(guards)]):continue
        nx=1<<((level+1)//2);ny=1<<(level//2)
        if center and i*S<=x0.interval()[0]*nx<=x0.interval()[1]*nx<=(i+1)*S and j*S<=3*w0.interval()[0]*ny<=3*w0.interval()[1]*ny<=(j+1)*S and convex(d[0],d[-1]):
            hess+=1;continue
        if level>=55 or count>30000:raise ArithmeticError((level,i/nx,j/ny,count))
        ax=level%2
        tmp=[split(v,ax) for v in d]
        for b in (0,1):
            stack.append(([v[b] for v in tmp],i if ax else 2*i+b,2*j+b if ax else j,level+1))
    print('boxes',count,'depth',deep,'convex',hess)
U=3+6*P({(1,0):(S,S)})
w=P({(0,1):(S,S)})/3
D=U*w*w
s=2*U*w-U*(U-6)/4
R=D*(U-T)-T*(T-6)/(3*(T-2))*(D-F(3,8))+s/(T-2)+s*s/25
guards=[s-F('.017'),-s-F('.017'),12*U*w-(U-3)**2]
check(D*R-F('.0004'),guards+[F('.002')-D,D-F('.30')])
check(D*R+s*s/20-F('.4')*(D-F(3,8))**2,guards+[F('.30')-D],True)
