"""Exact proof of a normalized-minimum band using exchange-symmetric pair potentials."""
import json
from fractions import Fraction as F
from itertools import product,combinations_with_replacement
from math import lcm
from pathlib import Path
import sys

try:
    from star_base import STAR,parameters,binverse
except ImportError:
    path=Path(__file__).resolve().parents[3]/"joint-certificates/qutrit-moments"
    sys.path.insert(0,str(path))
    from check import STAR,parameters,binverse


def plus(*terms):
    return tuple(sum(a*b[i] for a,b in terms) for i in range(4))


def variable_times(poly):
    assert not poly[-1]
    return (0,poly[0],poly[1],poly[2])


def polynomials(v):
    a,b,c,e,k,g,L,H,J,K=parameters(STAR)[:10]
    w=2*c/3-4*e/9+2*k/9+2*L/3
    same=F(1,3)+2*a+8*b/9+4*H/3
    one=(1,0,0,0);xx=(0,1,0,0)
    fx=(F(1,9),F(-2,3),1,0);fy=(F(-2,9),F(2,3),0,0)
    h=plus((F(1,3)-b/9,one),(2*a+b,xx),(H,fx),(2*H,fy))
    bx=plus((2*(c+k)/3,one),(2*L,xx),(J,fx),(2*K,fy))
    by=plus((2*(2*e-c)/3-2*L,one),(2*(2*g-k)/3,xx),(-2*K,fx),(-J,fy))
    bz=-2*(e+g)/3
    base=plus((1,h),(-F(1,3),bx),(-F(1,3),by),(-2*bz/3,xx))
    U=plus((1,base),(v-1,h));V=plus((1+2*v,h),(-1,base))
    return w,same,bx,by,U,V


def int_coeff(poly):
    poly=list(map(F,poly));q=lcm(*(y.denominator for y in poly))
    return tuple(x.numerator*(q//x.denominator) for x in poly)


def root_check(poly,x,y,depth=0):
    a,b,c,d=poly
    def terms(frac):
        n,k=frac.numerator,frac.denominator
        return ((d*n+c*k)*n+b*k*k)*n+a*k**3, (3*d*n+2*c*k)*n+b*k*k
    p,pl=terms(x); q,qr=terms(y)
    if p<0 or q<0:
        return False
    length=y.numerator*x.denominator-x.numerator*y.denominator
    if min(3*p*y.denominator+length*pl,3*q*x.denominator-length*qr)>=0:
        return True
    assert depth<24,"unresolved polynomial interval"
    mid=(x+y)/2
    return root_check(poly,x,mid,depth+1) and root_check(poly,mid,y,depth+1)


def decode(data,pad=None):
    v=F(str(data["v"]));ml=F(str(data["ml"]));mh=F(str(data["mh"]))
    R=3/(1-v)-2
    # These exact knots define the certificate. The last endpoint covers R*mh.
    if "scale" in data:
        P=list(map(F,data["P"]));S=list(map(F,data["S"]))
        coef=[F(x,data["scale"]) for x in data["coefs"]]
        if pad is None:pad=F(data["pad"])
    else:
        P=[F(j,3*(len(data["P"])-1)) for j in range(len(data["P"]))]
        if max(abs(float(x)-y) for x,y in zip(P,data["P"]))>1e-10:
            P=[F(round(x*10**12),10**12) for x in data["P"]]
            P[0]=F(0);P[-1]=F(1,3)
        S=[F(round(x*10**10),10**10) for x in data["S"]]
        S[0]=ml; S[-1]=R*mh
        coef=[F(round(x*10**10),10**10) for x in data["coefs"]]
        if pad is None:pad=max(F(0),min(F(1,5000),coef[-1]/8))
    assert P[0]==0 and P[-1]==F(1,3) and S[0]<=ml and S[-1]>=R*mh
    assert all(x<y for x,y in zip(P,P[1:])) and all(x<y for x,y in zip(S,S[1:]))
    lookup=dict()
    for i,node in enumerate(data["nodes"]):
        a,b,c,d=coef[4*i:4*i+4];lookup[tuple(node)]=(a-pad,b,c,d)
    mu,nu=coef[-3:-1]
    assert mu<=0 and len(coef)==4*len(lookup)+3
    return v,ml,mh,P,S,lookup,mu,nu,pad


def required_cells(v,ml,P,S):
    for ip,p in enumerate(P[:-1]):
        upper=(1+2*v)/(1-v+3*v*p)
        if p:
            upper=min(upper,ml+(1-ml)/p)
        lower=(1-v)/(v*(2-3*p))
        for js in range(len(S)-1):
            if S[js]<=upper and S[js+1]>=lower:
                yield ip,js


def scan_rows(cells,v,P,S,table,mu,nu,w,same,polar,mh):
    q=F(3,4); aa=F(1,2)-3*q/4+q**3/2; bb=3*q**3/4
    alpha=(1-v)/3
    assert polar>=0
    transform3=binverse(3);transform2=binverse(2)
    minimum=None
    for ip,js in cells:
        vertices=[table[ip+i,js+j] for i,j in product(range(2),repeat=2)]
        values=[]
        for a in range(4):
            x=F(a,3);p=(1-x)*P[ip]+x*P[ip+1]
            line=[]
            for b in range(3):
                y=F(b,2);s=(1-y)*S[js]+y*S[js+1]
                weights=[(1-x)*(1-y),(1-x)*y,x*(1-y),x*y]
                A,B,C,D=[sum(k*t[j] for k,t in zip(weights,vertices)) for j in range(4)]
                score=p*((w-v)*s+3*v*same*s*p*p+3*(A*(1-p)+B*(F(1,3)-p)+C/3+D*(1-p*s))-nu*(s-1)-F(1,10**12))-mu*(1-9*p)
                score-=polar*p*(s*(aa-bb*p)-2*alpha+v*mh/3)
                line.append(score)
            values.append(line)
        for i,j in product(range(4),range(3)):
            value=sum(transform3[i][a]*transform2[j][b]*values[a][b] for a,b in product(range(4),range(3)))
            if value<0:
                raise ArithmeticError(f"row Bernstein failed at cell {ip,js}, coefficient {i,j}={float(value)}")
            if minimum is None or value<minimum:minimum=value
    return minimum


def scan_pairs(cells,v,ml,P,S,table,bx,by,U,V):
    one=(1,0,0,0);xpoly=(0,1,0,0)
    # Node neighborhoods provide a safe, common region for both actual labels.
    active=sorted({(ip+i,js+j) for ip,js in cells for i,j in product(range(2),repeat=2)})
    bounds={}
    for ip,j in active:
        bounds[ip,j]=(P[max(ip-1,0)],S[max(j-1,0)],S[min(j+1,len(S)-1)])
    alpha=(1-v)/3
    count=0
    for ni,nj in combinations_with_replacement(active,2):
        i,a=ni;j,b=nj
        pl,sl,sh=bounds[ni];ul,tl,th=bounds[nj]
        cap1=1-2*alpha-alpha*tl/sh;cap2=1-2*alpha-alpha*sl/th
        if min(cap1,cap2)<0 or pl*sl+ul*tl+(1-pl-ul)*ml>1:
            continue
        xmax=min(F(1),(1-3*pl)*(1-3*ul)/(9*pl*ul)) if pl and ul else F(1)
        p,s,u,t=P[i],S[a],P[j],S[b]
        A,B,C,D=table[ni];E,G,H,J=table[nj]
        constant=plus((s*u+t*p,U),(s*p+t*u,V),(-A-E-D*t-J*s,one),(-B-G,xpoly))
        first=plus((s*u,by),(-s*p,bx),(-C,one))
        second=plus((t*p,by),(-t*u,bx),(-H,one))
        cuts=sorted({F(0),xmax,min(xmax,1-cap1),min(xmax,1-cap2)})
        intervals=list(zip(cuts,cuts[1:])) or [(F(0),F(0))]
        for l,r in intervals:
            def up(z,cap):
                if r<=1-cap:return plus((cap,z))
                assert l>=1-cap
                return plus((1,z),(-1,variable_times(z)))
            A1=up(first,cap1);A2=up(second,cap2)
            for b1,b2 in product(range(2),repeat=2):
                poly=plus((1,constant),(b1,A1),(b2,A2))
                if not root_check(int_coeff(poly),l,r):
                    raise ArithmeticError(f"pair failed {ni},{nj} x∈[{float(l)}, {float(r)}], switches {b1,b2}")
                count+=1
    return count


def verify(data,pad=None):
    v,ml,mh,P,S,table,mu,nu,pad=decode(data,pad)
    w,same,bx,by,U,V=polynomials(v)
    cells=list(required_cells(v,ml,P,S))
    if "scale" in data:
        polar=F(data.get("polar",0),data["scale"])
    else:
        polar=F(round(10**10*data.get("polar",0)),10**10)
    low=scan_rows(cells,v,P,S,table,mu,nu,w,same,polar,mh)
    count=scan_pairs(cells,v,ml,P,S,table,bx,by,U,V)
    print("Exact normalized trace-minimum band",v,ml,mh,"cells",len(cells),
          "pair polynomials",count,"row Bernstein min",float(low),"A padding",float(pad),flush=True)
    return v,ml,mh


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions.")
    for name in sys.argv[1:]:
        verify(json.loads(Path(name).read_text()))


def small_tail(v):
    """Exact rational constants in the pair-polar plus minimum default argument."""
    assert v==F(7,10)
    R=3/(1-v)-2;assert R==8
    root_hi=F(99,35)
    assert root_hi**2>R and R>1
    S=4*root_hi/(9*(1+root_hi)**2)
    q=F(53,70)
    assert F(1,2)<q*q<=1
    a=F(1,2)-3*q/4+q**3/2
    b=3*q**3/4
    threshold=F(27,80)
    gap=2*(1-v)/3-v*threshold/3-(a-b*S)
    assert gap>F(1,1000000)
    print("Exact pair-polar/default strategy covers m<=27/80; rational surplus",gap)
    return threshold
