from random import Random
import cmath, math
r=Random(10)
count=0
for _ in range(1000):
    p0,p1,p2=[r.random() for _ in range(3)]
    normal=p0+p1+p2
    p0,p1,p2=p0/normal,p1/normal,p2/normal
    p=(p1+p2)/2
    data=[tuple(r.random() for j in range(4)) for i in range(2)]
    a=[math.sqrt(q[0]*q[1]) for q in data]
    b=[math.sqrt(q[2]*q[3]) for q in data]
    R=p0*sum(a)+p*sum(b)
    c=R*2*r.random()*cmath.exp(2j*math.pi*r.random())
    w=c/max(R,abs(c))
    U=[v*w for v in a]
    D=[-v*w for v in b]
    for i,(u1,u2,d1,d2) in enumerate(data):
        assert abs(U[i])**2<=u1*u2+1e-12 and abs(D[i])**2<=d1*d2+1e-12
        count+=2
    fit=p0*sum(U)-p*sum(D)
    assert abs(abs(c-fit)-max(0,abs(c)-R))<1e-12
    count+=1
x,y,A=0.5,0.49,10**8
assert (A-1)*(x-y)/4>(math.sqrt(A)+1)*(math.sqrt(x*y)+(x+y)/2)
print(f"{count+1} analytic-certificate numerics passed")
