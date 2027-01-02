"""Directed fixed-point enclosures for the exact merged-flag theorem.
Run with python3 -IS check_family.py, with assertions enabled.
"""
from fractions import Fraction as F
from math import isqrt
if not __debug__:
    raise RuntimeError("Enable assertions")
D = 10**80


class I:
    def __init__(self, x=0, y=None, raw=False):
        if raw:
            self.lo, self.hi = x, y
        else:
            assert isinstance(x, (int, str, F))
            self.lo = F(x)*D//1
            self.hi = -(-F(x if y is None else y)*D//1)
        assert self.lo <= self.hi

    def __add__(self, b):
        b = ii(b)
        return I(self.lo+b.lo, self.hi+b.hi, True)
    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo, True)

    def __sub__(self, b):
        return self + (-ii(b))

    def __rsub__(self, a):
        return ii(a) + (-self)

    def __mul__(self, b):
        b = ii(b)
        z = [a*t for a in (self.lo, self.hi) for t in (b.lo, b.hi)]
        return I(min(z)//D, -(-max(z)//D), True)
    __rmul__ = __mul__

    def __truediv__(self, b):
        b = ii(b)
        assert b.hi < 0 or b.lo > 0
        return self * I(D*D//b.hi, -(-D*D//b.lo), True)

    def __rtruediv__(self, a):
        return ii(a)/self

    def __gt__(self, b):
        return self.lo > ii(b).hi

    def __ge__(self, b):
        return self.lo >= ii(b).hi

    def __lt__(self, b):
        return self.hi < ii(b).lo

    def __repr__(self):
        def fmt(n):
            return f"{n//D}.{n%D:080d}".rstrip("0")
        assert self.lo >= 0
        return "["+fmt(self.lo)+", "+fmt(self.hi)+"]"


def ii(x):
    return x if isinstance(x, I) else I(x)


def rt(x):
    x = ii(x)
    return I(isqrt(x.lo*D), isqrt(x.hi*D)+1, True)


def equations(b, p, V):
    """F = (gap, gap_b, gap_p) and the interval Jacobian, variable order b,p,V."""
    A = (1-V)/3
    u = A*(1+b)
    z = A*(1-2*b)+p
    y = 1-b-z
    q = u-p
    assert min(y.lo,z.lo,p.lo,q.lo,(b-u).lo,b.lo) > 0
    out = [I() for i in range(3)]
    J = [[I() for i in range(3)] for j in range(3)]
    # Each part has the form k sqrt(f g) for bilinear f and g.
    # Record value, gradient and bV mixed partial (the only nonzero second partial).
    def term(k, f1, f2):
        f, df, fm = f1
        g, dg, gm = f2
        w = rt(f*g)
        der = [(df[i]*g+f*dg[i])/(2*w) for i in range(3)]
        out[0] += k*w
        for i in range(2):
            out[1+i] += k*der[i]
            for j in range(3):
                h = df[i]*dg[j]+df[j]*dg[i]
                if (i,j) == (0,2):
                    h += fm*g+gm*f
                J[i+1][j] += k*(h-2*der[i]*der[j])/(2*w)
        for j in range(3):
            J[0][j] += k*der[j]
    term(1, (y,[2*A-1,-1,(1-2*b)/3], F(-2,3)),
         (z,[-2*A,1,(2*b-1)/3], F(2,3)))
    term(I(1)/2, (p,[0,1,0],0), (q,[A,-1,-(1+b)/3],F(-1,3)))
    term(rt(3)/2, (b,[1,0,0],0), (b-u,[1-A,0,(1+b)/3],F(1,3)))
    # -V sqrt(b) and derivatives
    w = rt(b)
    out[0] -= V*w
    out[1] -= V/(2*w)
    J[0][0] -= V/(2*w)
    J[0][2] -= w
    J[1][0] += V/(4*b*w)
    J[1][2] -= 1/(2*w)
    return out, J


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def cross(a,b):
    return [a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3)]


def isolate():
    center = [I("0.52381833760778412276791665546932065529829702529963"),
              I("0.08062554767638004288500908661923989529318967825410"),
              I("0.83079597291900137315043436900531726268595634433586")]
    radius = I("1e-44")
    box = [c+I("-1e-44","1e-44") for c in center]
    f, J = equations(*center)
    _, W = equations(*box)
    det = dot(J[0],cross(J[1],J[2]))
    columns = [[x/det for x in cross(J[i-2],J[i-1])] for i in range(3)]
    for i, row in enumerate(zip(*columns)):
        shift = dot(row,f)
        residual = [int(i==j)-dot(row,col) for j,col in enumerate(zip(*W))]
        norm = sum(max(-x.lo,x.hi) for x in residual)
        assert norm*2 < D and max(-shift.lo,shift.hi)*2 < radius.lo
    print("Stationary root enclosed")
    for x in box:
        print(x)
    return box


def check_costs(b,p,V):
    A = (1-V)/3
    u = A*(1+b)
    q = u-p
    z = A*(1-2*b)+p
    y = 1-b-z
    x = 1/(1+b)
    r = x*rt(b)
    d = 1/(r*(y-z)/rt(y*z)-(2*x-1))
    h = d*(1-x)-1+d*r/2*(rt(p/q)-rt(3*b/(b-u)))
    s = h+d
    assert s>1 and d>0 and h>0 and 1+h-d*(1-x)>0
    assert d+h-2*d*r > 3*A*s
    assert d > A*(1+2*s) and h > A*(1+2*s)
    print("Cost conditions passed")


def pick(b,V):
    """Exact bisection just to choose rational endpoint samples."""
    if b == 1:
        return F(1,2)
    A = (1-V)/3
    u = A*(1+b)
    lo, hi = max(F(0),A*(2*b-1)), min(u,1-b+A*(2*b-1))
    assert lo < hi
    for _ in range(30):
        t = (lo+hi)/2
        z = A*(1-2*b)+t
        y = 1-b-z
        # Derivative sign chosen by interval, with either answer acceptable at a tie.
        slope = (I(y-z)/rt(y*z)) + I(u-2*t)/(2*rt(t*(u-t)))
        if slope > 0:
            lo=t
        else:
            hi=t
    return (lo+hi)/(2*u)


def endpoint(t,m,V):
    ell = pick(t,V)
    A = (1-V)/3
    u = A*(1+t)
    p = ell*u
    z = A*(1-2*t)+p
    y = 1-t-z
    assert min(y,z,p,u-p,t-u) >= 0
    C = rt(y*z)+(rt(p*(u-p))+rt(3*t*(t-u)))/2
    return 2*rt(m)*C > V*(t+m)


def cover(l,h,V,depth=0):
    assert depth < 24
    m = (l+h)/2
    if endpoint(l,m,V) and endpoint(h,m,V):
        return 1
    return cover(l,m,V,depth+1)+cover(m,h,V,depth+1)


def check_lower(p,V):
    for i in range(5000,5500):
        b = I(F(i,10000),F(i+1,10000))
        _, J = equations(b,p,V)
        assert J[1][0] > 0
    W = F("0.830795972920")
    assert V < W
    A = (1-W)/3
    B = F(7,100)
    assert 1-W-2*A*(1+B) > 0 and W > rt(3*B)
    assert rt((W+A-B)*(1-W-2*A*(1+B))) > W*rt(B)-B*rt(3)/2
    pieces = cover(B,F(1,2),W)+cover(F(11,20),F(1),W)
    print(f"Lower bound passed including 500 curvature cells and {pieces} tangent pieces")


if __name__ == "__main__":
    b,p,V = isolate()
    check_costs(b,p,V)
    check_lower(p,V)
