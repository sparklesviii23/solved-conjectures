"""Exact rational rectangular interval calculations on the smallest singular value."""
from fractions import Fraction as Q

def certify(u, a, b, bound, domains=((Q(0), Q(1)),), min_e=None):
    # Exact check with subdivision of d in [0,1]. Negative result from a
    # coarse box is never used to exclude its points.
    pending = [(l, r, 0) for l, r in domains]
    count = 0
    depth_used = 0
    min_margin = Q(1)
    while pending:
        l, r, depth = pending.pop()
        # p=hm is at most each cap if a triple fails the tilted test.
        p = min((3-l*l)/2, (u*u*(3-l)**2-3+r*r)/2)
        if p < 0 or p*p < l*l*(3-2*r*r):
            count += 1
            continue
        # D <= r² (E - cmin). The resulting quadratic in E has its
        # maximum at its vertex or the upper endpoint of E.
        cmin = l*l*(3-r*r)-Q(9,4)
        E = min(Q(3,4), p*p+r*r*(3-l*l)-Q(9,4))
        if min_e is not None and E < min_e:
            count += 1
            continue
        E = min(E, (a+r*r)/(2*b)) if b else E
        score = (a+r*r)*E - b*E*E - r*r*cmin
        if score < bound:
            min_margin = min(min_margin, bound-score)
            count += 1
            depth_used = max(depth_used, depth)
            continue
        if depth >= 30:
            raise AssertionError((l,r,score))
        mid = (l+r)/2
        pending.extend([(l,mid,depth+1),(mid,r,depth+1)])
    return count, depth_used, min_margin

class I:
    """Closed rational intervals for the algebraic tangent at Hesse."""
    def __init__(self, l, r=None):
        self.l, self.r = Q(l), Q(l if r is None else r)
        assert self.l <= self.r

    def __add__(self, other):
        other = other if isinstance(other, I) else I(other)
        return I(self.l + other.l, self.r + other.r)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.r, -self.l)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        other = other if isinstance(other, I) else I(other)
        ends = [x*y for x in (self.l,self.r) for y in (other.l,other.r)]
        return I(min(ends),max(ends))

    __rmul__ = __mul__

    def inverse(self):
        assert self.l*self.r > 0
        return I(1/self.r,1/self.l)


def verify_sharp_low_defect():
    # d is the smallest positive square-root eigenvalue of the Hesse Gram.
    h = I('.48368952529595', '.48368952529596')
    poly = lambda x: 8*x**6-24*x**4+18*x**2-3
    assert poly(h.l)<0<poly(h.r)
    assert 18-48*h.r**2>0  # derivative is positive for 0<x<=h.r.
    uu = (6-3*h*h)*(3-h).inverse()*(3-h).inverse()
    uhi = Q('.914739044')
    assert Q('.90')**2 < uu.l <= uu.r < uhi*uhi
    assert (3+Q('.90'))**2 > 18*uu.r  # strict SIC right endpoint
    def boundary(d):
        p = (uu*(3-d)*(3-d)-3+d*d)*Q(1,2)
        pp = d-uu*(3-d)
        e = p*p+d*d*(3-d*d)-Q(9,4)
        ep = 2*p*pp+6*d-4*d*d*d
        dp = 2*d*p*(p+d*pp)
        return p,pp,e,ep,dp
    _,_,_,eh,dh = boundary(h)
    a = -dh*eh.inverse()
    ac = Q('.355929')
    assert ac-Q('.0000001') < a.l <= a.r < ac+Q('.0000001')
    # Outside the tangent interval allow for the algebraic slope error,
    # using |E|<=9/4. Raising u enlarges the hypothesized failing set.
    left,right=Q('.475'),Q('.495')
    far=certify(uhi,ac,Q(1),Q(3,8)-Q('.0000003'),
                ((Q(0),left),(right,Q(1))),Q('-.1'))
    # Inside the interval the spectral maximum occurs at the failure cap.
    # f(d)=D_cap + a E_cap - E_cap² has f(h)=3/8, f'(h)=0.
    for j in range(200):
        d=I(left+Q(j,10000),left+Q(j+1,10000))
        p,pp,e,ep,_=boundary(d)
        assert p.l>0 and (d*d+a-2*e).l>0
        ppp=1+uu
        epp=2*(pp*pp+p*ppp)+6-12*d*d
        dpp=2*(p+d*pp)*(p+d*pp)+2*d*p*(2*pp+d*ppp)
        fpp=dpp+(a-2*e)*epp-2*ep*ep
        assert fpp.r<0
    low=Q(1,12500)
    # Cauchy over three off-diagonal pairs gives
    # |E|² <= (243/2)*delta/(1-128*delta) <= 1/100.
    assert Q(243,2)*low < Q(1,100)*(1-128*low)
    assert Q('.009')**2 > low
    assert (a.l+Q(1,2)-Q('3.065')*Q('.009')
            -Q('.448')*(Q(5,3)+25*low))>0
    print("Sharp flag tilt for design defect up to",low,"far boxes",far[0])


def verify():
    u,b = Q(91226,100000),Q(14161,100000)
    v=(4*u*u-1)/3
    rows = [certify(u,3*b,b,Q(3,8))]
    print("Common-offset ququart global transfer", v)
    U = Q(91474, 100000)
    assert (4*U*U-1)/3 > Q('0.782330022834')
    # The linear test has a small intercept, covered by moment slack.
    A = Q('.42439')
    extra = Q('.02564')
    rows.append(certify(U,A,Q(0),Q(3,8)+extra))
    start,stop = Q('.009'),Q('.012')
    # For .009 <= delta <= .012 use the improved cubic moment bound;
    # its dominant cubic in sqrt(delta) has positive derivative here.
    assert 4**2*Q(30)**-1 < Q('.7303')**2
    assert 6**2*Q(56)**-1 < Q('.8018')**2
    k = Q('3.065')
    assert 2*(Q('.7303')+Q('.8018'))<k
    assert Q('.095')**2>start and Q('.11')**2>stop
    assert start*(A+Q(1,2)-k*Q('.095'))>Q(2,9)*extra
    assert A+Q(1,2)-Q(3,2)*k*Q('.11')>0
    assert 5*stop**2+A*stop>Q(2,9)*extra
    # Small delta and at most eight labels.
    a,b,c = Q('.488'),Q('.723'),Q('.0100')
    rows.append(certify(U,a,b,Q(3,8)+c))
    e = Q(1,128)
    # Cubic bound contributes at least gamma*delta across this range.
    gamma = Q(1,2)-k*Q('.095')
    for delta in (e,start):
        assert (a+gamma)*delta-3*b*(delta-e) >= Q(2,9)*c
    for count,depth,margin in rows:
        print('accepted',count,'boxes; depth',depth,'strict scalar margin',margin)
    # Two complementary moment rows improve the visibility for every defect.
    u2 = Q('.9126')
    a,b = Q('.4354'),Q('.2636')
    a2,c2 = Q('.4167'),Q('.00677')
    more = [certify(u2,a,b,Q(3,8)), certify(u2,a2,Q(0),Q(3,8)+c2)]
    edge = Q('.0022')
    assert Q('.047')**2>edge
    assert (Q(1,2)-k*Q('.047'))+a-3*b > 0
    assert edge*(a2+Q(1,2)-k*Q('.047'))>Q(2,9)*c2
    assert a2+Q(1,2)-Q(3,2)*k*Q('.11')>0
    assert a2*stop+5*stop**2>Q(2,9)*c2
    v2=(4*u2*u2-1)/3
    print("Improved all-defect transfer",v2,"boxes",[row[0] for row in more])
    # Distinct triples have lower variance than the pairwise square bound.
    rows3 = [('.380','2.19','-.0060'),('.435','1.63','-.0047'),
             ('.465','1.2','-.0023'),('.4754','.943','0'),
             ('.4774','.7724','.0022'),('.4755','.6512','.0041'),
             ('.4718','.5651','.0057'),('.4219','0','.0192')]
    u3=Q('.914')
    assert certify(U,Q(0),Q(0),Q('.448'))[0]>0
    assert 64*14<900  # 8 sqrt(14)/3 < 10
    assert 16**2*2 < 8**2*14  # total cubic coefficient in t is negative
    constants=[tuple(map(Q,row)) for row in rows3]
    counts=[certify(u3,a,b,Q(3,8)+c)[0] for a,b,c in constants]
    # w=sqrt(delta); interval sweep up to .012 where the old sharp gate takes over.
    def margin(w,W,a,b,c):
        d=w*w;D=W*W
        return (a+Q(1,2)-k*W)*d-Q('.448')*(Q(5,3)+25*D)*D*b-Q(2,9)*c
    for j in range(1100):
        l,r=Q(j,10000),Q(j+1,10000)
        assert max(margin(l,r,a,b,c) for a,b,c in constants)>0,(l,r)
    v3=(4*u3*u3-1)/3
    print("Distinct-triple global transfer",v3,"cell counts",counts)
    verify_sharp_low_defect()
    return v3

if __name__ == '__main__':
    verify()
