"""Average-spectrum qutrit checker. Run Python 3.10+ without -O.

Only exact integer and rational operations enter the test. This file and
the explicit certificate suffice. Edges have the code 4*tail + head.
"""
import gzip
import json
import sys
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations, product
from math import lcm, prod

if not __debug__:
    raise RuntimeError("Enable assertions")

cache = lru_cache(None)
THREE = (0, 1, 2)
FOUR = (0, 1, 2, 3)
V3 = tuple(permutations(THREE))
V4 = tuple(permutations(FOUR))
ZERO = (0, 0, 0)
UNIT = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
ID = (-1, -1, ())
EPS = (-1, -1)


def add(d, k, v):
    if v:
        d[k] = d.get(k, 0) + v


def exact(a, b):
    q, r = divmod(a, b)
    assert r == 0
    return q


def plus(a, b):
    return (a[0]+b[0], a[1]+b[1], a[2]+b[2])


def edge(i, j):
    return () if i == j else (4*i+j,)


def sorted_edges(x):
    return tuple(sorted(x))


def reverse(x):
    return tuple(4*(e % 4) + e//4 for e in x)


def adjoint(m):
    i, j, x = m
    return j, i, sorted_edges(reverse(x))


def relabel(m, p):
    i, j, x = m
    y = sorted_edges(4*p[e//4]+p[e % 4] for e in x if p[e//4] != p[e % 4])
    if i == -1:
        return -1, -1, y
    return p[i], p[j], y


def traced(m):
    i, j, x = m
    if i == -1:
        return 3, m
    return 1, (-1, -1, sorted_edges(x + edge(j, i)))


@cache
def determinant(rows, cols):
    terms = []
    for p in permutations(range(len(rows))):
        inv = sum(a > b for h, a in enumerate(p) for b in p[h+1:])
        x = tuple(4*r+cols[j] for r, j in zip(rows, p) if r != cols[j])
        terms.append(((-1)**inv, sorted_edges(x)))
    return terms


@cache
def adjugate(rows, cols):
    """det(U*V)I - V adj(U*V) U*. Columns are given by their slot indices."""
    out = [(c, -1, -1, x) for c, x in determinant(rows, cols)]
    for i, a in enumerate(rows):
        for j, b in enumerate(cols):
            first = rows[:i] + rows[i+1:]
            second = cols[:j] + cols[j+1:]
            for c, x in determinant(first, second):
                out.append((-(-1)**(i+j)*c, b, a, x))
    return out


@cache
def outer(a, b):
    if not a:
        return ((1, -1, -1, ()),)
    if len(a) == 1:
        return ((1, a[0], b[0], ()),)
    return adjugate(a, b)


def weights(tags):
    """A signed tag t encodes u[abs(t)-1] if positive, its complement to 3 otherwise."""
    out = {ZERO: 1}
    for t in tags:
        assert 1 <= abs(t) <= 3
        nxt = {}
        for e, h in out.items():
            add(nxt, plus(e, UNIT[abs(t)-1]), h if t > 0 else -h)
            if t < 0:
                add(nxt, e, 3*h)
        out = nxt
    return out


def gram(n, lower):
    """Exact symmetric elimination on successively smaller trailing triangles."""
    assert n > 0 and n*(n+1)//2 == len(lower)
    it = iter(lower)
    a = [[next(it) for _ in range(i+1)] for i in range(n)]
    b = [row.copy() for row in a]
    previous = 1
    for j in range(n):
        pivot = b[j][j]
        assert pivot > 0
        for i in range(j+1, n):
            r = b[i]
            for k in range(j+1, i+1):
                r[k] = exact(pivot*r[k] - r[j]*b[k][j], previous)
        previous = pivot
    for i in range(n):
        for j in range(n):
            z = a[i][j] if i >= j else a[j][i]
            if z:
                yield i, j, z


def check_edges(x, vertices):
    assert all(t//4 in vertices and t % 4 in vertices and t//4 != t % 4 for t in x)
    return tuple(x)


def generator(g, slots):
    col, x = g
    assert len(col) <= 2 and len(set(col)) == len(col) and set(col) <= set(slots)
    return tuple(col), check_edges(x, slots)


def check_type(rows, mode):
    sizes = {len(a) for row in rows for c, a, x in row}
    assert len(sizes) == 1 and (mode != 'R' or sizes == {0})


def expansion(rows, lower, subset, tags):
    """Expand directed entries, including both triangles. Apply minor last."""
    partial = {}
    for i, j, value in gram(len(rows), lower):
        powers = plus(tags[i], tags[j])
        for c, a, x in rows[i]:
            for d, b, y in rows[j]:
                ex = x + reverse(y)
                for s, u, v, t in outer(a, b):
                    add(partial, (powers, u, v, sorted_edges(ex+t)), c*d*s*value)
    for (e, u, v, x), t in partial.items():
        if t:
            for f, y in determinant(subset, subset):
                yield e, (u, v, sorted_edges(x+y)), t*f


@cache
def sortings(e):
    ep = tuple(sorted(e, reverse=True))
    return ep, tuple(p for p in V3 if all(e[i] == ep[p[i]] for i in THREE))


@cache
def orbit(k, a, m):
    # k=0 is marked cost a, k=1 fixes excluded slot 3, k=2 fixes both a and 3.
    choices = (p for p in V4 if (k == 1 or p[a] == 0) and (k == 0 or p[3] == 3))
    return min(relabel(t, p) for p in choices for t in (m, adjoint(m)))


class Edges(dict):
    # Scalar polynomials in directed overlaps. Omit loops on unit columns.
    def __add__(self,other):
        h=Edges(self)
        for e,v in other.items():
            add(h,e,v)
        return Edges((e,v) for e,v in h.items() if v)

    def __sub__(self,other):
        return self+Edges((e,-v) for e,v in other.items())

    def __mul__(self,other):
        h=Edges()
        for e,v in self.items():
            for f,w in other.items():
                add(h,sorted_edges(e+f),v*w)
        return Edges((e,v) for e,v in h.items() if v)

    def __pow__(self,p):
        assert p>=0
        h=Edges({():1})
        for i in range(p):
            h=h*self
        return h

    def star(self):
        return Edges((reverse(e),v) for e,v in self.items())

@cache
def spherical(mode,m,n,p,q,k):
    one=Edges({():1})
    def G(i,j):return Edges({edge(i,j):1})
    x=G(0,1)*G(1,0)
    y=G(0,k)*G(k,0)
    g=G(1,k)-G(1,0)*G(0,k)
    b=G(0,1)*G(k,0)
    u=g*g.star()
    d=(one-x)*(one-y)-u
    l=m-n
    r=(g if l>=0 else g.star())**abs(l)
    if min(m,n)==1:
        r=r*(u-d if m==n else u-d-d)
    elif min(m,n)==2:
        r=r*(u*u-u*d-u*d-u*d-u*d+d*d)
    r=r*((x+x-one)**p)*((y+y-one)**q)
    a=l-(mode!='s')
    t=r*((b if a>=0 else b.star())**abs(a))
    terms=[]
    def pair(i,j,X,sign=1):
        for h,v in X.items():
            terms.append((i,j,h,sign*v))
            terms.append((j,i,reverse(h),sign*v))
    if mode=='s':
        pair(-1,-1,t)
    else:
        pair(1,k,t,-1 if mode=='c' else 1)
        if mode=='c':
            pair(-1,-1,t*g.star())
    return tuple(terms)


class Proof:
    def __init__(self, data):
        self.n = data['contacts']
        assert 4 <= self.n <= 9
        self.v = Q(data['v'])
        assert 0 < self.v < 1 and data['scale'] > 0
        self.alpha = (1-self.v)/3
        self.ratio = 1/self.alpha-2
        # The integer multiplier clears all small denominators before corrections.
        self.mult = 9*lcm(2*3*(self.n-2),self.n-1,8, self.alpha.denominator, self.ratio.numerator)
        assert len(data['cap'])==2
        self.cap=Q(*data['cap'])
        assert Q(1,2)<=self.cap<=1
        self.mult*=self.cap.denominator
        self.H=defaultdict(lambda:[{},{},{}])
        self.total = self.mult*data['scale']
        self.T = defaultdict(lambda: [{}, {}, {}])
        self.C = defaultdict(lambda: [{}, {}, {}])
        self.four = [{}, {}, {}]
        self.data = data

    def triple(self, target, e, i, m, z):
        ep, labels = sortings(e)
        arr = target[ep]
        for p in labels:
            add(arr[p[i]], relabel(m, p), z)

    def cost4(self, a, m, z):
        if a not in m[:2]:
            add(self.four[0], orbit(0, a, m), z)

    def test(self, e, mode, i, j, m, z):
        def cost(a, op, t):
            if e is None:
                self.cost4(a, op, t)
            else:
                self.triple(self.C, e, a, op, t)
        if mode == 'S':
            cost(i, m, z)
        elif mode == 'R':
            assert m[:2] == EPS
            cost(i, m, z)
            cost(j, m, -exact(z*self.ratio.denominator, self.ratio.numerator))
        elif mode == 'P':
            assert e is not None
            n, t = traced(m)
            cost(i, t, z*3*n)
            a, b, x = m
            for h in THREE:
                y = x if a < 0 else sorted_edges(x + edge(b, h) + edge(h, a))
                self.triple(self.C, plus(e, UNIT[h]), i, (-1, -1, y), -z)
        else:
            assert mode in ('B', 'T')
            n, t = traced(m)
            q = exact(z*n*self.alpha.numerator, self.alpha.denominator)
            if mode == 'B':
                cost(i, t, z*n-2*q)
                cost(i, m, -z)
                cost(j, m, z)
                cost(j, t, -q)
                return
            cost(i, m, z)
            cost(i, t, -q)
            if e is not None:
                self.triple(self.T, e, i, m, z)
            else:
                assert i == 0
                add(self.four[1], orbit(1, 0, m), z)
                add(self.four[1], orbit(1, 0, t), -exact(z*n, 3))
                for a in THREE:
                    add(self.four[2], orbit(2, a, t), (2 if a == i else -1)*z*n)

    def harmonic(self):
        for mode, m, n, power, rows, lower in self.data["harmonic"]:
            assert mode in ('s','v','c') and m in THREE and n in THREE and power in THREE
            if mode=='s': assert m>=n
            assert all(e in (0,1) and p in THREE for e,p in rows)
            for i,j,z in gram(len(rows),lower):
                e,p=rows[i]
                f,q=rows[j]
                for k in (1,2):
                    ex=(power,e,f) if k==2 else (power,e+f,0)
                    val=z*self.mult if k==2 else exact(z*self.mult,self.n-2)
                    for a,b,x,w in spherical(mode,m,n,p,q,k):
                        self.triple(self.C,ex,0,(a,b,x),exact(w*val,2))

    def drift(self,e,i,m,z):
        # Coefficient in front of the smaller plane eigenvalue of A_i.
        a,b,x=m
        if a<0:
            self.triple(self.H,e,i,m,2*z)
        elif i not in (a,b):
            self.triple(self.H,e,i,(-1,-1,sorted_edges(x+edge(b,a))),z)
            self.triple(self.H,e,i,(-1,-1,sorted_edges(x+edge(b,i)+edge(i,a))),-z)

    def spectrum(self):
        # Insert a second family of centred terms paired with h_i (I-P_i).
        data=self.data
        assert len(data['hz'])==289
        other=Proof({**data,'z':data['hz']+[0]})
        other.targets(centred=True)
        for e,ar in other.C.items():
            for i,mp in enumerate(ar):
                for (a,b,x),z in mp.items():
                    if a<0:add(self.H[e][i],(-1,-1,x),2*z)
                    elif i not in (a,b):
                        add(self.H[e][i],(-1,-1,sorted_edges(x+edge(b,a))),z)
                        add(self.H[e][i],(-1,-1,sorted_edges(x+edge(b,i)+edge(i,a))),-z)
        # Nonnegative multipliers on the global average condition.
        from math import comb
        d=data['rad']
        assert d>=0
        it=iter(data['average'])
        for k in range(d+1):
            for e in ([ZERO,UNIT[0],(1,1,0)] if d else [ZERO]):
                coef=next(it)
                assert coef>0
                for l in range(d-k+1):
                    mul=coef*self.mult*(-1)**l*comb(d-k,l)
                    g=(-1,-1,(1,4)*(k+l))
                    for i in THREE:
                        w=mul*(self.n-2 if i==2 else 1)
                        self.triple(self.H,plus(e,UNIT[i]),i,g,w)
                        self.triple(self.C,plus(e,UNIT[i]),i,g,exact(w*(self.cap.numerator-self.cap.denominator),self.cap.denominator))
        assert next(it,None) is None

    def triples(self):
        self.spectrum()
        it=iter(self.data['hgram'])
        combined = {}
        for mode, i, j, factors, sub, rows, lower in self.data['triples']:
            assert i in THREE and j in THREE
            assert len(set(sub)) == len(sub) and set(sub) <= set(THREE)
            tags, gens = [], []
            for t, a, x in rows:
                assert all(1 <= h <= 3 for h in t)
                tags.append(tuple(t.count(h) for h in (1, 2, 3)))
                gens.append([(1, *generator((a, x), THREE))])
            check_type(gens, mode)
            co = weights(factors)
            if mode=='S':
                for e,m,z in expansion(gens,next(it),tuple(sub),tags):
                    for w,c in co.items():add(combined,(plus(e,w),'H',i,j,m),z*c)
            for e, m, z in expansion(gens, lower, tuple(sub), tags):
                for w, c in co.items():
                    add(combined, (plus(e, w), mode, i, j, m), z*c)
        assert next(it,None) is None
        for key,z in combined.items():
            if z:
                e,md,i,j,m=key
                if md=='H':self.drift(e,i,m,z*self.mult)
                else:
                    if md=='S':self.drift(e,i,m,-z*self.mult)
                    self.test(*key,z*self.mult)

    def quartets(self):
        combined = {}
        for mode, sub, rows, lower in self.data['quartets']:
            assert mode in ('T', 'B', 'S', 'R') and len(set(sub)) == len(sub) and set(sub) <= set(FOUR)
            gens = [[(c, *generator(g, FOUR)) for c, g in row] for row in rows]
            check_type(gens, mode)
            for _, m, z in expansion(gens, lower, tuple(sub), [ZERO]*len(rows)):
                add(combined, (mode, m), z)
        for (mode, m), z in combined.items():
            if z:
                self.test(None, mode, 0, 1, m, z*self.mult)

    def kernels(self):
        for mode, e, rows, lower in self.data['kernels']:
            assert mode in ('B', 'S', 'R') and e in (0, 1)
            gens = [generator(g, THREE) for g in rows]
            check_type([[(1, a, x) for a, x in gens]], mode)
            for i, j, z in gram(len(rows), lower):
                a, x = gens[i]
                b, y = gens[j]
                q = z*self.mult
                c = -exact(q, 3) if e else q
                for s, u, v, t in outer(a, b):
                    m = (u, v, sorted_edges(x+reverse(y)+t))
                    self.test((1, 1, 2), mode, 0, 1, m, c*s)
                    if e:
                        self.test((1, 1, 1), mode, 0, 1, m, q*s)
                # Change only the second generator to the other completion slot.
                b1 = tuple(3 if h == 2 else h for h in b)
                y1 = relabel((-1, -1, y), (0, 1, 3))[2]
                for s, u, v, t in outer(a, b1):
                    m = (u, v, sorted_edges(x+reverse(y1)+t+((11,) if e else ())))
                    self.test(None, mode, 0, 1, m, c*s)

    def zeros(self):
        for k, a, b, x, r in self.data['zeros']:
            assert k in THREE and len(a) == len(b) and len(a) in (3, 4)
            assert set(a) <= set(FOUR) and set(b) <= set(FOUR)
            x = check_edges(x, FOUR)
            a, b = tuple(a), tuple(b)
            if len(a) == 3:
                assert k != 2
                terms = adjugate(a, b)
            else:
                terms = [(s, -1, -1, t) for s, t in determinant(a, b)]
            for s, i, j, y in terms:
                m = (i, j, sorted_edges(x+y))
                if k == 0:
                    self.cost4(0, m, r*s*self.mult)
                else:
                    add(self.four[k], orbit(k, 0, m), r*s*self.mult)

    def transfers(self):
        for k, i, j, x, z, value in self.data['transfer']:
            assert k in (0,1,2) and (z in (1,2,3) if k==0 else z==3)
            if k==2:assert i==j==-1
            assert i == j == -1 or i in FOUR and j in FOUR
            x = check_edges(x, FOUR)
            mon = i, j, x
            w = value*self.mult
            if k==0:
                self.cost4(0, mon, w)
            else:
                add(self.four[k],orbit(k,0,mon),w)
            # Regard |i><j| as an open chain with start i and finish j.
            left = [a//4 for a in x if a % 4 == z]
            right = [a % 4 for a in x if a//4 == z]
            uses = len(left)+(i == z)
            assert uses == len(right)+(j == z) and uses in (0, 1)
            y = tuple(t for t in x if z not in divmod(t, 4))
            if i == j == z:
                m = -1, -1, y
            elif i == z:
                m = right[0], j, y
            elif j == z:
                m = i, left[0], y
            elif uses:
                m = i, j, y+edge(left[0], right[0])
            else:
                m = mon
            ren = [a-(a > z) for a in FOUR]

            def insert(e, h, coeff):
                h = relabel(h, ren)
                for q in (h, adjoint(h)):
                    if k==0:
                        self.triple(self.C,e,0,q,exact(coeff,2))
                    elif k==1:
                        # Transfer the traceless projection of the sum defect.
                        n,t=traced(q)
                        self.triple(self.T,e,0,q,exact(coeff,2))
                        self.triple(self.T,e,0,t,-exact(coeff*n,6))
                    else:
                        # The common component is removed by the correction map.
                        self.triple(self.T,e,0,q,exact(coeff,18))
            insert((1, 1, 1), m, -w*(3 if uses else 9))
            for a in FOUR:
                if a != z:
                    p = tuple(a if r == z else r for r in FOUR)
                    insert(plus((1, 1, 1), UNIT[ren[a]]), relabel(mon, p), w)

    def targets(self,centred=False):
        # Direct word construction. X,Y,Z are slots 0,1,2. Empty word is I.
        z = self.data['z']
        assert len(z)==290 and (z[-1]==0 if centred else z[-1]>0)
        coeff = iter(z)

        def word(w):
            if not w:
                return ID
            return w[0], w[-1], sorted_edges(4*a+b for a, b in zip(w, w[1:]) if a != b)

        def put(e, m, c):
            self.triple(self.C, e, 0, m, exact(c.numerator*self.mult, c.denominator))

        def herm(e, w, c, extra=()):
            a, b, x = word(w)
            m = a, b, sorted_edges(x+extra)
            put(e, m, c*Q(1, 2))
            put(e, adjoint(m), c*Q(1, 2))

        def powers(h):
            # Expand (2 tr(XY) - 1)^h directly.
            for bits in product((0, 1), repeat=h):
                r = sum(bits)
                yield (-1)**(h-r)*2**r, (1, 4)*r

        def conditional(f):
            for h in range(3):
                co = [next(coeff) for _ in range(9)]
                for b, x in powers(h):
                    for q in THREE:
                        e = plus(f, UNIT[q])
                        t = b*(Q(1) if q == 2 else Q(1, self.n-2))
                        # L = sum_q u_q c_q (P_q - I/3).
                        for l, s in (((q,), t), ((), -t/3)):
                            for j, r in enumerate(((0,), (1,), (0, 1))):
                                # Real trace of the closed chain.
                                w = r+l
                                a, d, y = word(w)
                                extra = x+y+edge(d, a)
                                herm(e, (), s*co[j], extra)
                                herm(e, (1,), s*co[3+j], extra)
                            herm(e, l, s*co[6], x)
                            herm(e, (1,)+l, s*co[7], x)
                            herm(e, (1, 0)+l, s*co[8], x)
            for h in range(4):
                for w in ((), (1,)):
                    c = next(coeff)
                    for b, x in powers(h):
                        for e, s in ((UNIT[2], self.n-2), (ZERO, -9), (UNIT[0], 1), (UNIT[1], 1)):
                            herm(plus(f, e), w, Q(c*b*s, self.n-2), x)

        def row(f):
            a, b, c = [next(coeff) for j in THREE]
            v = plus(f, UNIT[1])
            put(v, ID, a)
            put(v, (-1, -1, (1, 4)), b)
            put(v, (1, 1, ()), c)
            put(f, ID, Q(-9*a-3*b-3*c, self.n-1))
            put(plus(f, UNIT[0]), ID, Q(a+b, self.n-1))

        for f in ((2, 0, 0), (0, 2, 0), (2, 1, 0), (1, 2, 0)):
            conditional(f)
        row((2, 0, 0))
        for f in (ZERO, UNIT[0], UNIT[1], (1, 1, 0)):
            conditional(f)
        row(UNIT[0])
        row(ZERO)
        put(UNIT[0], ID, Q(next(coeff), 6))
        assert next(coeff, None) is None

    def mass(self, e, i):
        # Bound the distinct-label sum with cost trace in position i, in units of M.
        a,b = sorted((t for j,t in enumerate(e) if j!=i), reverse=True)
        assert b>=0 and e[i]>=0
        # A - B*u_i majorizes the two remaining weight factors summed over (j,k).
        if a==0:
            A,B = (self.n-1)*(self.n-2),0
        elif b==0:
            t=(self.n-2)*3**(a-1)
            A,B = 9*t,t
        elif a==1:
            A,B = Q((self.n-2)*81,self.n-1), Q((self.n-2)*15,self.n-1)
        else:
            t=18*3**(a+b-3)
            A,B = 9*t,t
        if e[i]==0:
            return A*(3+(self.n-3)*self.ratio)-9*B
        return 9*3**(e[i]-1)*A

    def finish(self):
        charge=0
        # The h_i are real and at most s_i/2. Combine conjugate scalar cycles.
        for e,arr in self.H.items():
            for i,mp in enumerate(arr):
                reduced={}
                for (a,b,x),z in mp.items():
                    assert a==b==-1
                    add(reduced,min(x,sorted_edges(reverse(x))),z)
                den=2*len(sortings(e)[1])*self.total
                charge+=Q(sum(abs(j) for j in reduced.values()),den)*self.mass(e,i)
        print('spectrum charge',charge)
        for e in sorted(self.C.keys() | self.T.keys()):
            ts = self.T[e]
            # Corrections K_i in units before division by nine.
            ks = []
            for i in THREE:
                k = {}
                for j, t in enumerate(ts):
                    for m, z in t.items():
                        n, h = traced(m)
                        add(k, h, z*n*(2-3*(i == j)))
                        add(k, m, -3*z)
                ks.append(k)
            mx = max(bound(k) for k in ks)
            loss = 0
            for i in THREE:
                y = {m: 9*r for m, r in self.C[e][i].items()}
                for m, z in ks[i].items():
                    n, h = traced(m)
                    add(y, m, z)
                    add(y, h, -n*z*self.alpha)
                loss += (bound(y, i)+self.v*mx)*self.mass(e,i)
            g = len(sortings(e)[1])
            err = loss/(9*g*self.total)
            print('triple', e, err, flush=True)
            charge += err
        vals = [Q(sum(abs(r) for r in c.values()), self.total) for c in self.four]
        a, b, d = vals
        print('four absolute sums',*vals)
        cost = 9*(self.n-1)*(self.n-2)*(self.n-3)*Q(9, self.n-1)**3*(a+4*b+Q(4, 9)*d)
        raw = Q(3*(self.n-1)*(self.n-2)//2*self.data['z'][-1], self.data['scale'])
        net = raw - charge - cost
        print('target', raw, 'triple charge', charge, 'quartet charge', cost)
        print('visibility', self.v, 'net', net, flush=True)
        assert net > 0
        print('PASS')
        return net

    def run(self):
        self.targets()
        self.transfers()
        self.zeros()
        self.kernels()
        self.quartets()
        self.harmonic()
        self.triples()
        return self.finish()


def bound(matrix, project=None):
    """Eliminate the clockwise scalar cycle using the three-column identity."""
    out = {}
    todo = [(m, t) for m, t in matrix.items() if t]
    while todo:
        (a, b, x), t = todo.pop()
        if a == -1 and 1 in x and 6 in x and 8 in x:
            y = list(x)
            for u in (1, 6, 8):
                y.remove(u)
            for c, i, j, z in adjugate(THREE, THREE):
                if i == -1 and z == (1, 6, 8):
                    assert c == 1
                    continue
                todo.append(((i, j, sorted_edges(tuple(y)+z)), -t*c))
        elif project not in (a, b):
            add(out, (a, b, x), t)
    return sum(abs(z) for z in out.values())


def integers(val):
    if type(val) is list:
        for x in val:
            integers(x)
    else:
        assert type(val) is int


def read(path):
    with gzip.open(path) as f:
        data = json.load(f)
    assert type(data["v"]) is str
    for key, x in data.items():
        if key in ("triples", "quartets", "kernels"):
            for mode, *body in x:
                assert mode in ("T", "S", "B", "P", "R")
                integers(body)
        elif key == "harmonic":
            for mode, *body in x:
                assert mode in ("s","v","c")
                integers(body)
        elif key != "v":
            integers(x)
    return data


if __name__ == '__main__':
    certificate = read(sys.argv[1])
    expected = Q(sys.argv[2]) if len(sys.argv) > 2 else Q(3, 4)
    assert Q(certificate['v']) == expected
    assert certificate["contacts"] == int(sys.argv[3])
    print("contact slots",certificate["contacts"])
    assert len(certificate['cap'])==2 and Q(*certificate['cap'])==Q(sys.argv[4])
    print("average cap",Q(sys.argv[4]))
    Proof(certificate).run()
