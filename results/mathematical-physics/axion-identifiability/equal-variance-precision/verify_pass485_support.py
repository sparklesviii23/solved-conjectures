from fractions import Fraction as Q
from collections import defaultdict
def norm(a): return {x:v for x,v in a.items() if v}
def add(*xs):
    z=defaultdict(Q)
    for a in xs:
        for x,v in a.items():z[x]+=v
    return norm(z)
def scale(a,c): return norm({x:c*v for x,v in a.items()})
def conv(a,b):
    z=defaultdict(Q)
    for x,v in a.items():
        for y,w in b.items():z[x+y]+=v*w
    return norm(z)
e={-1:Q(1,2),1:Q(1,2)}
cnt=0
for i in range(1,9):
    t=Q(i,9)
    for j in range(1,12):
        s=Q(j,40)
        rho={-s:Q(1,3),0:Q(1,3),s:Q(1,3)}
        mu=add(scale(e,t),scale(rho,1-t))
        G=Q(i+j,7)
        theta=add(scale(conv(mu,mu),G),{Q(-1,2):Q(2,7),Q(1,2):Q(2,7)})
        A=theta[2]
        D=sum(v for x,v in theta.items() if 1-s<=x<=1+s)
        assert 4*A/(4*A+D)==t and 4*A/t**2==G
        assert {x-1:v/D for x,v in theta.items() if 1-s<=x<=1+s}==rho
        u=add(e,{0:Q(j,11)})
        v=add(e,{0:Q(i+12,13)})
        difference=add(conv(u,u),scale(conv(v,v),-1))
        assert set(difference)<=set([-1,0,1])
        assert add(conv(v,v),difference)==conv(u,u)
        cnt+=1
print(f'PASS {cnt} exact isolated-band recovery and central-atom alias checks')
