"""Rational certificates for Four-draw-primal.md. Requires only the standard library."""
from fractions import Fraction as Q
from math import prod
from itertools import product, combinations
import gram
from verify_mixed import load
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
COEFFICIENTS=[Q(x*9994,10**12) for x in [-32327674,54527537,156613169,83124848,-61567614,-28609282,2391429]]
TAU=Q(".00039028")
def shifted_minors(t,r,s,sign,test=None):
    a,b,c,e,f,g,L=COEFFICIENTS
    ambient=4
    p=[r,(1-r)*s,(1-r)*(1-s)]
    T=[1+t,1-t,0]
    V=[x*x-x for x in T]
    dot=sum(x*y for x,y in zip(T,p))
    h0=Q(1,3)+a*(dot+t*t-Q(3,ambient))+b*(sum(x*y for x,y in zip(V,p))/2-Q(1,ambient**2))
    diag=[]
    off=[]
    for i,(y,l,z) in enumerate(zip(p,T,V)):
        diag.append(h0+L*(dot*y-t*t*l-(dot-2*t*t)/3)+(c*(2*y-l)+e*(2*z-2*y*l-(4*t*t-2*dot)/3)
                     +f*(2*t*t*y-dot*l/2-(2*t*t-dot)/3)
                     +g*(l*l*y-((1-t*t)*p[1-i] if i<2 else 0)-2*z*y))/3)
    for i,j in combinations(range(3),2):
        extra=1-t*t if (i,j)==(0,1) else Q(0)
        off.append(L*dot+(2*c-e*(T[i]+T[j])+f*(2*t*t+extra*(1+sign)/2)
                    +g*(T[i]*T[j]-V[i]-V[j]-sign*extra))/3)
    if test is not None:
        ray,y=test
        den=sum(x*x for x in ray)
        nrm=sum(x*x for x in y)
        return (sum(w*w*a for w,a in zip(y,diag))+
                2*sum(y[i]*y[j]*ray[i]*ray[j]*a/den for (i,j),a in zip(combinations(range(3),2),off)))/nrm
    # Entry ij is off_ij times sqrt(p_i p_j) after diagonal rephasing.
    reserve=2*TAU*(1-t*t)*(1-r)*(1-s)/3
    d0,d1,d2=[v-reserve for v in diag]
    a01,a02,a12=off
    minor2=d0*d1-a01*a01*p[0]*p[1]
    det=(minor2*d2-d0*a12*a12*p[1]*p[2]-d1*a02*a02*p[0]*p[2]
         +2*a01*a02*a12*p[0]*p[1]*p[2])
    assert all(isinstance(z,Q) for z in [d0,minor2,det])
    return d0,minor2,det,h0-L*(dot-2*t*t)/3-(2*e+f)*(2*t*t-dot)/9


def checked_box(order,sg):
    deg=(3*order,2*order,2*order)
    dims=tuple(k+1 for k in deg)
    net=[gram.triple_minors(*(Q(x,k) for x,k in zip(ix,deg)),sg)[order-1]
         for ix in product(*(range(n) for n in dims))]
    for axis,degree in enumerate(deg):
        inv=gram.binverse(degree)
        for ix in gram.lines(dims,axis):
            vals=[net[i] for i in ix]
            for i,row in zip(ix,inv):net[i]=sum(x*y for x,y in zip(row,vals))
    # Check interpolation against a point outside the defining tensor grid.
    from math import comb
    point=(Q(3,11),Q(4,17),Q(5,19))
    basis=[[comb(n,i)*z**i*(1-z)**(n-i) for i in range(n+1)] for n,z in zip(deg,point)]
    actual=gram.triple_minors(*point,sg)[order-1]
    assert actual==sum(v*prod(row[j] for row,j in zip(basis,ix)) for v,ix in
                       zip(net,product(*(range(n) for n in dims))))
    net=[int(x*10**45//1) for x in net]
    paths=[list(gram.lines(dims,j)) for j in range(3)]
    count=0
    stack=[(net,0)]
    while stack:
        block,depth=stack.pop()
        if min(block)>0:
            count+=1
            continue
        assert depth<60 and max(block)>0
        a,b=[0]*len(net),[0]*len(net)
        for ix in paths[depth%3]:
            vals=[block[i] for i in ix]
            for i,j in zip(ix,reversed(ix)):
                a[i],b[j]=vals[0],vals[-1]
                vals=[(v+w)//2 for v,w in zip(vals,vals[1:])]
        stack.extend([(a,depth+1),(b,depth+1)])
    return count


def check_qutrit():
    from verify_mixed import positive_polynomial
    gram.ambient=3
    rows=[]
    for tt,ray,sg,y in load('wall4_cuts.json')['tests']:
        den=sum(x*x for x in ray)
        r=Q(ray[0]**2,den)
        s=Q(ray[1]**2,den-ray[0]**2) if r<1 else Q(0)
        row=[]
        for j in range(6):
            gram.params=[Q(i==j) for i in range(7)]
            row.append(gram.triple_minors(Q(tt,100000),r,s,sg,(ray,y))-Q(1,3))
        rows.append(row)
    obj=[0,0,Q(2,3),Q(-4,9),Q(2,9),0]
    aug=[list(col)+[-Q(a)] for col,a in zip(zip(*rows),obj)]
    for j in range(6):
        k=next(k for k in range(j,6) if aug[k][j])
        aug[j],aug[k]=aug[k],aug[j]
        aug[j]=[x/aug[j][j] for x in aug[j]]
        for k in range(6):
            if k!=j:aug[k]=[x-aug[k][j]*y for x,y in zip(aug[k],aug[j])]
    weights=[r[-1] for r in aug]
    assert min(weights)>0
    assert all(sum(m*r[j] for m,r in zip(weights,rows))==-obj[j] for j in range(6))
    cap=sum(weights)/3
    assert cap<Q('.659291')
    gram.params=[Q(k,10**9) for k in [-375616661,561706270,1892310995,982318728,-745492085,-303658036,0]]
    leaves=[gram.boxcheck(i,s) for s in [-1,1] for i in (1,2,3)]
    a,b,c,e,f,g,_=gram.params
    w=sum(x*y for x,y in zip(obj,gram.params))
    assert w==Q(741700861,1125000000)<cap
    # A binary draw splits into two constant-label masses and a residual binary effect.
    m,j,u=map(Q,(".043116",".003467",".00000028"))
    def minors(x):
        h=Q(1,3)+2*a*x+b*(x-Q(1,9))
        A=2*(c+f)/3
        B=(-2*c+4*e-2*f*x+4*g*x)/3
        C=-2*(e+g)/3
        tr=A+B+2*C*x
        det=(1-x)*(A*B-C*C*x)
        J=2*h+tr/3-m-j*x
        S=h-tr/3-u
        return J,2*J-tr,J*J-J*tr+det,S,2*S+tr,S*S+S*tr+det
    for i,degree in enumerate([1,1,3,1,1,3]):
        positive_polynomial(lambda x:minors(x)[i],degree,0,1)
    h=Q(1,3)+2*a+Q(8,9)*b
    R=Q("7.11")
    U=3*(h-m-j)/81
    Z=(m+j/3)/3
    margin,K=Q(".012715"),Q(".0366395")
    for y in [1,R]:
        positive_polynomial(lambda x:y*(U*x**3+Z*x*x-margin*x)-K*(x-1),3,0,3)
    gain=margin+3*u*(1-Q(1,3))**2/8
    recovered=w/(1-gain)
    assert (R+2)*(1-recovered)>=3
    print('Qutrit raw',w,'upper < 0.659291, recovered',recovered,'leaves',leaves)

def check_ququart():
    from verify_mixed import repeat_gain
    old=repeat_gain()
    a,b,c,e,f,_,L=COEFFICIENTS
    k=Q(1,3)-3*a/4-b/16
    g=Q(".0000014")
    A=2*TAU-g
    import wall4_algebra
    wall4_algebra.verify(A,g)
    assert 0<g<3*k and A+g==2*TAU
    w=c/2-e/4+f/8+3*L/8+3*k/32
    original=gram.triple_minors
    try:
        gram.triple_minors=shifted_minors
        leaves=[gram.boxcheck(i,s) for s in [-1,1] for i in (1,2,3)]
    finally:
        gram.triple_minors=original
    # Rational necessary cut for uniform top reserve, independent of the SDP solver.
    ray=[4202615,4202614,8042143]
    y=[6728240,6728239,-3075969]
    norm=sum(x*x for x in ray)
    r=Q(ray[0]**2,norm)
    s=Q(ray[1]**2,norm-ray[0]**2)
    top_cap=3*shifted_minors(Q(0),r,s,1,(ray,y))/((1-r)*(1-s))
    assert 2*TAU<top_cap<Q(".000780586")
    signal=Q(3,16)*A-(A/2+g)/8
    assert signal==(A-g)/8>0
    v=(w+signal/4)*old[4]/w
    assert (Q('6.12')+3)*(1-v)>=4
    assert v>old[4] and v>Q('.560965')
    print('Four-dimensional raw',w+signal/4,'recovered',v,'leaves',leaves)
    return old

def check_five():
    from low_cover import verify_cover
    from master_ladder import check_tetra
    verify_cover(3)
    check_tetra()
    v,u,b=Q('.79313'),Q('.67'),Q('.82')
    t=Q(7,1000)
    m=(1+2*v)/3
    slack=(1-v/b)/3-v/u*t/(1-t)-(m*t+(v/u-1)*t/3)/(3-t)
    assert slack>0 and 1-v/b-m*t>0
    assert (v/u)*Q(1,512)/2<(1-v/Q('.796'))/3
    assert (1-v/Q('.79845'))/3>(2*v/u-1)*Q(1,1000)
    z=(6*v-1)/4
    assert z>Q(1,2) and 8*z**3-6*z-1>0
    print('Five outcomes: small trace <=',t,'relative tetrahedron radius 1/1000; 64 by 64 phase reduction')

def verify():
    gram.boxcheck=checked_box
    gram.verify()
    check_qutrit()
    old=check_ququart()
    assert old[3]>Q('.67')
    check_five()
    import wall4_fibre
    wall4_fibre.verify()
if __name__=='__main__':verify()
