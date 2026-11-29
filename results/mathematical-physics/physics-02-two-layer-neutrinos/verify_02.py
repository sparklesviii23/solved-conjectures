from math import sin, cos, sqrt
from itertools import product
def obs(z,L1,L2,v1,v2,c):
    s=sqrt(1-c*c)
    w1,w2=(sqrt(z*z-2*c*v*z+v*v) for v in (v1,v2))
    a,b=w1*L1,w2*L2
    X=s*z*(sin(a)*cos(b)/w1+cos(a)*sin(b)/w2)
    Y=s*z*(v2-v1)*sin(a)*sin(b)/(w1*w2)
    return (X*X+Y*Y)/(s*s)
def pred(z,L1,L2,v1,v2,c):
    a,b=L1*(z-c*v1),L2*(z-c*v2)
    phi=a+b; Q=L1*v1*v1+L2*v2*v2
    G=(1-c*c)*Q*sin(2*phi)/2+c*(v1+v2)*sin(phi)**2+c*(v1-v2)*(cos(2*b)-cos(2*a))/2
    return sin(phi)**2+G/z
N=0
for L1,L2,v1,v2,c in product((.5,1),(1,1.5),(0,.25,2),(.25,1,2),(-.4,.5)):
    for z in (1000,2500,4000):
        actual=obs(z,L1,L2,v1,v2,c)
        assert abs(actual-pred(z,L1,L2,v1,v2,c))*z*z<150
        assert abs(actual-obs(z,L2,L1,v2,v1,c))<1e-11
        assert abs(obs(z,L1,L2,-v1,-v2,c)-obs(-z,L1,L2,v1,v2,c))<1e-11
        N+=1
print(N,'numerical expansion and symmetry diagnostics passed.')
