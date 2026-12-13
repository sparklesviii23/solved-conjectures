"""Check interior values of the matrix control conversion and a sharpness obstruction."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent.resolve()))
import proof as p
from fractions import Fraction as Q
from math import comb,isqrt
assert __debug__
original=p.controls
def test(i,j,m,data,parameters):
    # Collect the Bernstein coefficients and evaluate at an interior point.
    h,k=Q(2,5),Q(3,7)
    weights=[comb(3,r)*h**r*(1-h)**(3-r)*comb(5,l)*k**l*(1-k)**(5-l)/720 for r in range(4)for l in range(6)]
    values=[]
    def collect(M):
        z=original(M)
        values.append(sum(a*b for a,b in zip(z,weights)))
        return z
    p.controls=collect
    try:assert p.cell(i,j,m,data,parameters)
    finally:p.controls=original
    unit,den,tau,F=parameters
    z=[(r*(1-h)*(1-k)+s*h*(1-k)+t*(1-h)*k+u*h*k)/unit for r,s,t,u in zip(*data)]
    w=values[0]
    assert w>0
    values=[t/w for t in values[1:]]
    U=[z[:2],values[:2],values[2:4]]
    assert U[1]==z[2:4]
    s=(i+h)/m;t=(j+k)/m
    r=[s*s*t*t,t*t,Q(1)]
    H=1+t*t
    a=1+(1+Q(i,m)**2)*Q(j,m)**2
    b=1+(1+Q(i+1,m)**2)*Q(j+1,m)**2
    scale=m*m*2**30
    lo=Q(isqrt(int(a*scale*scale)),scale)
    hi=Q(1+isqrt(int(b*scale*scale)),scale)
    W=sum(r)
    L=(W+lo*hi)/(lo+hi);M=(lo+hi)/2
    R=(W+M*M)/(2*M)
    assert 0<=L<=R and L*L<=W<=R*R
    assert len(values)==10
    for v,zeta in enumerate((L,R)):
        V=[z[4:],[values[4],values[6+2*v]],[values[5],values[7+2*v]]]
        x=(Q(tau,den));y=Q(F,den)
        B=r[0]*(r[1]-1)/H
        C=2*s*t*t*zeta/H
        Y=[(H,0),(-1+B,C),(-r[1]-B,-C)]
        for idx in range(3):
            a,b=(idx-1)%3,(idx+1)%3
            for d in (0,1):
                assert sum(r[l]*U[l][d]for l in range(3))==0
                assert r[a]*(x*U[a][d]+V[a][d])+r[b]*(x*U[b][d]-V[b][d])==y*Y[idx][d]
            h1,h2=U[idx];v1,v2=V[idx]
            f=(h1-v2)**2+(h2+v1)**2
            g=(h1+v2)**2+(h2-v1)**2
            assert 4-f-g>=0 and 4*f*g<=(4-f-g)**2
    return 1
def run():
    with p.gzip.open(p.root/'coupling.json.gz','rt')as f:fields=p.json.load(f)
    count=0
    for params,tree in fields:
        def visit(i,j,m,node):
            if node[0]==1:return test(i,j,m,node[1],params)
            return sum(visit(2*i+q%2,2*j+q//2,2*m,r)for q,r in enumerate(node[1:]))
        count+=visit(0,0,1,tree)
    print("tilt levels",len(fields),"interior checks",count,"endpoint identities",12*count)
    tau=Q(11,40)
    v=Q(979,1000)
    root=Q(244948,10**5)
    assert 0<root and root**2<6
    m=2*v*(root+1)-4
    assert m>0 and m*m>(2+tau)**2+(1+2*tau)**2
    print("restricted tilt 11/40 obstruction below 979/1000")
    print("PASS")
if __name__=="__main__":run()
