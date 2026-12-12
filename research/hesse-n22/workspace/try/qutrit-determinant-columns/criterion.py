"""Rational checks for the overlap-sum theorem and the N22 cutoffs."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

def mul(a,b):
    v=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[i+j]+=x*y
    return v

def add(*a):
    return [sum(t[i] for t in a if i<len(t)) for i in range(max(map(len,a)))]

def scale(c,a):
    return [c*x for x in a]

def ratio():
    # r=x^2 with 7/12 <= x <= 1. Check one sufficient polynomial after shifting.
    assert F(17,12)**2>2 and F(7,10)**2<F(1,2)
    assert (2-F(7,12))**2>2
    x=[F(7,12),1]
    sub=add([1],scale(-1,x))
    a=mul(add([1],x),add(x,scale(F(7,10),mul(sub,sub))))
    poly=add(scale(3,mul(a,a)),scale(F(-17,3),x),scale(-2,mul(sub,sub)))
    assert min(poly)>0
    print("shifted coefficients",*poly)

def algebra():
    # Rational u_i arise from any rational acute triangle with sides u_i.
    # w_i=(u_j^2+u_k^2-u_i^2)/2. No normalization is required.
    count=0
    for u in product(range(1,13),repeat=3):
        w=[F(sum(j*j for j in u),2)-i*i for i in u]
        if min(w)<=0: continue
        def term(i):
            j,k=(i+1)%3,(i+2)%3
            return w[i]/(u[j]*u[k])
        a,b,c=map(term,range(3))
        p=a*b*c
        assert p==w[0]*w[1]*w[2]/(u[0]*u[1]*u[2])**2
        t=sum(w[(i+1)%3]*w[(i+2)%3]/(u[(i+1)%3]*u[(i+2)%3])**2 for i in range(3))
        assert a*a+b*b+c*c==t==1-2*p
        assert (a+b+c-1)**2==2*(1-a)*(1-b)*(1-c)>=2*p
        z=sum(F(i,j) for i in u for j in u)-3
        d=z-6
        assert d>=0
        # sqrt(P) (d+2 sqrt(2)) <= 1
        b0=1-p*(d*d+8)
        assert b0>=0 and b0*b0>=32*d*d*p*p
        count+=1
    print("rational triangle cross-checks",count)

def cutoffs():
    v=F(79313,100000)
    assert (3+6*v)*(6*v-3)**2>24 and v>F(1,2)
    for cap in (F(1,2),F(13,25),F(14,25),F(3,5),F(13,20),F(3,4),F(4,5),F(1)):
        a=(1-v)/(3*cap)
        assert 0<a<=F(1,3) and 18*a<4*(1-a)
        s=4*a*(1-a)
        nu=F(1,6)-2*s/9
        if cap==1:
            assert nu==F(11096851969,101250000000)
        print("cap",cap,"squared error",a,"S",s,"defect",nu)
    assert nu<F(137,1250)

if __name__=="__main__":
    ratio()
    algebra()
    cutoffs()
    print("PASS")
