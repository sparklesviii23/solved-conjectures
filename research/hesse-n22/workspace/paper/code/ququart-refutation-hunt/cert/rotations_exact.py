"""Integer arithmetic replay for coherent rotations, including interpolation."""
from fractions import Fraction as F
from math import isqrt


def sqrt_floor(n):
    den=10**30
    return F(isqrt(n*den**2),den)


def hesse_entry(label,i,j):
    z,x=divmod(label,3)
    a,b=(i-x)%3,(j-x)%3
    if a==0 or b==0 or max(i,j)==3:
        return F(0),F(0)
    coeff=F((1 if a==b else -1),6)
    phase=z*(a-b)%3
    if not phase:
        return coeff,F(0)
    return -coeff/2,coeff*(1 if phase==1 else -1)*sqrt_floor(3)/2


def effect_entry(label,i,j,s,c):
    if label not in (0,9):
        return hesse_entry(label,i,j)
    h,_=hesse_entry(0,i,j)
    f=int(i==j==3)
    cross=0
    if 3 in (i,j) and i!=j:
        k=min(i,j)
        cross=[0,1,-1][k]*sqrt_floor(6)/6
    if label==0:
        return c*c*h+s*s*f+c*s*cross,F(0)
    return s*s*h+c*c*f-c*s*cross,F(0)


def tetra_entry(label,i,j,s,c):
    if label in (0,4):
        left,right=(c,s) if label==0 else (-s,c)
        vector=(left,0,right,0)
        return F(1,2)*vector[i]*vector[j], F(0)
    block,label=divmod(label,4)
    a,b=i-2*block,j-2*block
    if a not in (0,1) or b not in (0,1):
        return F(0),F(0)
    if a==b:
        return (F(1,6) if a==0 else F(1,3)),F(0)
    phase=((a-b)*(label-1))%3
    if phase==0:
        return sqrt_floor(2)/6,F(0)
    return -sqrt_floor(2)/12,(1 if phase==1 else -1)*sqrt_floor(6)/12


def nominal_simulator(record,n):
    den=record['den']
    basis_list, labels, weights=record['bases'],record['labels'],record['weights']
    assert len(weights)==len(labels)==len(basis_list) and sum(weights)==den
    real=[[[0]*4 for _ in range(4)] for _ in range(n)]
    imag=[[[0]*4 for _ in range(4)] for _ in range(n)]
    max_gram_error=0
    for U, reports, mass in zip(basis_list,labels,weights):
        assert mass>=0 and len(reports)==4 and len(U)==4 and all(len(r)==4 for r in U)
        for i in range(4):
            gram_row=0
            for j in range(4):
                re=im=0
                for k in range(4):
                    x,y=U[k][i]
                    u,v=U[k][j]
                    re+=x*u+y*v
                    im+=x*v-y*u
                    a=reports[k]
                    assert 0<=a<n
                    x,y=U[i][k]
                    u,v=U[j][k]
                    real[a][i][j]+=mass*(x*u+y*v)
                    imag[a][i][j]+=mass*(y*u-x*v)
                gram_row+=abs(re-den**2*int(i==j))+abs(im)
            max_gram_error=max(max_gram_error,gram_row)
    eta=F(max_gram_error,den**2)
    assert eta<F(1,100)
    return real,imag,eta


def verify_record(record,tetra=False):
    t=F(record['t'])
    s,c=2*t/(1+t*t),(1-t*t)/(1+t*t)
    w=F(record['v'])
    assert 0<t<1 and 0<w<1
    n=8 if tetra else 10
    re,im,eta=nominal_simulator(record,n)
    den3=record['den']**3
    worst=0
    for a in range(n):
        tr=F(1,3) if a<9 else F(1)
        if a==0:
            tr+=2*s*s/3
        if a==9:
            tr-=2*s*s/3
        if tetra:
            tr=F(1,2)
        for i in range(4):
            row=0
            for j in range(4):
                x,y=(tetra_entry if tetra else effect_entry)(a,i,j,s,c)
                x=w*x+int(i==j)*(1-w)*tr/4
                row+=abs(x-F(re[a][i][j],den3))+abs(w*y-F(im[a][i][j],den3))
            worst=max(worst,row)
    # Nearest polar basis is within eta of the nominal matrix; up to
    # four projector errors per reported effect. Square-root truncation
    # in the algebraic target adds < 8e-30 to any row sum.
    err=worst+4*(2+eta)*eta+F(8,10**30)
    # Each of nine incident label-pair tests contributes reserve
    # (1-a)*tr(E_i)/36 >= (1-a)/108. Shift its two complementary
    # outputs by +/-a*(err_i-err_j)/10, preserving positivity.
    penalty=F(14) if tetra else F(216,10)
    achieved=w/(1+penalty*err)
    return t,achieved


def verify(records):
    points=sorted(verify_record(record) for record in records)
    T=F(78233002283306,10**14)
    assert len(points)==len(set(t for t,_ in points))
    assert min(w for _,w in points)>T
    for (t,w),(u,z) in zip(points,points[1:]):
        # E=A P(theta) A*, ||A||<=1. A rotating unit-line projector
        # has derivative norms 1 and 2. For theta=2 atan(t),
        # |theta'|<=2 and |theta''|<=4t<2, giving a bound of 10.
        gap=u-t
        assert 10*gap**2/8 < (1-(T+u*u/25)/min(w,z))/12
    print('Certified',len(points),'irreducible extremal coherent-rotation centers.')
    assert points[0][0]==F(1,10000) and points[-1][0]==F(83,200)
    print('Continuous floor t4 + t^2/25 for half-angle parameter t in [1/10000, 83/200].')
    return dict(points)

def verify_tetra(records):
    T=F('0.78233002283306')
    tetra_lo=F('0.78558330492978')
    tetra_hi=tetra_lo+F(1,10**14)
    points=[(F(0),tetra_lo)]+sorted(verify_record(r,tetra=True) for r in records)
    assert points[1][0]==F(1,100) and points[-1][0]==F(83,200)
    assert len(points)==len(set(t for t,_ in points))
    for (t,w),(u,z) in zip(points,points[1:]):
        target=tetra_hi+u*u/40 if t else F(7851,10000)
        # Both moving effects are one half of a rotated unit projector.
        assert 5*(u-t)**2/8 < (1-target/min(w,z))/8
    assert F(1,4000) < (1-T/F(7851,10000))/14
    print('Whole tetrahedral bridge >=0.7851. Operator radius 1/4000 passes at t4.')
    print('For t in [1/100,83/200] the floor is the direct-sum threshold + t^2/40.')
    return dict(points)
