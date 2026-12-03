"""Exact Q(sqrt(3)) feasible moment assignment for the SDP at visibility 3/4."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys
from zipfile import ZipFile, is_zipfile

from model_v2 import build_model
from polar_cut import I, add, conj, mul, plus, scale, times, p0, p1, p2
from verify_flag_sos_v2 import check_primal, is_psd


class Sqrt3:
    """Number a+b√3, ordered by exact comparison of rational squares."""

    def __init__(self, a=0, b=0):
        self.a, self.b = F(a), F(b)

    @staticmethod
    def lift(value):
        return value if isinstance(value, Sqrt3) else Sqrt3(value)

    def __add__(self, other):
        other = self.lift(other)
        return Sqrt3(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Sqrt3(-self.a, -self.b)

    def __sub__(self, other):
        return self + -self.lift(other)

    def __rsub__(self, other):
        return self.lift(other) + -self

    def __mul__(self, other):
        other = self.lift(other)
        return Sqrt3(self.a*other.a + 3*self.b*other.b, self.a*other.b + self.b*other.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.lift(other)
        norm = other.a**2 - 3*other.b**2
        return self * Sqrt3(other.a/norm, -other.b/norm)

    def __rtruediv__(self, other):
        return self.lift(other) / self

    def __eq__(self, other):
        other = self.lift(other)
        return self.a == other.a and self.b == other.b

    def __lt__(self, other):
        difference = self - other
        a, b = difference.a, difference.b
        if a <= 0 and b <= 0:
            return a < 0 or b < 0
        if a >= 0 and b >= 0:
            return False
        return a*a > 3*b*b if a < 0 else a*a < 3*b*b

    def __gt__(self, other):
        return self.lift(other) < self

    def __abs__(self):
        return -self if self < 0 else self


def real(z):
    return z[0] - z[1]/2


def zsum(values):
    result = (0, 0)
    for value in values:
        result = add(result, value)
    return result


def trace_product(a, b):
    return zsum(mul(a[i][j], b[j][i]) for i in range(3) for j in range(3))


def zmul(a, b):
    return [[zsum(mul(x,y) for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def data():
    units = [(1,0),(0,1),(-1,-1)]
    rays, projectors, costs = [], [], []
    for phase in range(3):
        ray = [(0,0), units[phase], mul((-1,0), units[(2*phase)%3])]
        for axis in range(3):
            v = ray[axis:]+ray[:axis]
            rays.append(v)
            P = scale([[mul(x,conj(y)) for y in v] for x in v], F(1,2))
            R = scale(I, 0)
            missing = v.index((0,0))
            R[missing][missing] = (1,0)
            A = plus(scale(plus(I,scale(P,-1)), F(1,4)), scale(R, F(1,2)))
            projectors.append(P)
            costs.append(A)
    return rays, projectors, costs


def symmetric_powers(rays):
    gram = []
    for v in rays:
        row = []
        for w in rays:
            inner = zsum(mul(conj(a), b) for a,b in zip(v,w))
            cube = mul(mul(inner,inner),inner)
            row.append(mul((F(1,24),0), cube))
        gram.append(row)
    power, values = gram, {}
    for k in range(1,20):
        if k > 1:
            power = zmul(power, gram)
        a,b = zsum(power[i][i] for i in range(9))
        assert b == 0
        values[f'sym{k}'] = F(a)
    return values


def inputs():
    rays, P, A = data()
    SA = [times(U,U) for U in A]
    PP = [[times(U,V) for V in P] for U in P]
    AA = [[times(U,V) for V in A] for U in A]
    x = [[real(trace_product(U,V)) for V in P] for U in P]
    a = [[real(trace_product(U,V)) for V in A] for U in P]
    z = [[real(trace_product(U,V)) for V in A] for U in A]
    e = [[real(trace_product(U,V)) for V in SA] for U in P]
    spectral = symmetric_powers(rays)

    @lru_cache(None)
    def polar(k):
        i,j,l = k
        L = plus(plus(P[i],P[j]),P[l])
        L2 = times(L,L)
        poly = plus(plus(scale(I,p0),scale(L,p1)),scale(L2,p2))
        sq = times(poly,poly)
        residual = plus(times(L,times(sq,sq)),scale(sq,-2))
        return poly,residual

    @lru_cache(None)
    def atom(kind, *labels):
        if kind in ('p','s','q','g'):
            return {'p':F(1,9), 's':F(1), 'q':F(5,8), 'g':F(1,2)}[kind]
        if kind.startswith('sym'):
            return spectral[kind]
        if len(labels) == 2:
            i,j = labels
            return {'x':x, 'a':a, 'e':e, 'z':z}[kind][i][j]
        i,j,k = labels
        if kind == 'b':
            return real(trace_product(PP[i][j],P[k]))
        if kind == 'im':
            coefficient = abs(trace_product(PP[i][j],P[k])[1])/2
            return Sqrt3(0, coefficient) if coefficient else F(0)
        if kind == 'bppa':
            return real(trace_product(PP[i][j],A[k]))
        if kind == 'bpaa':
            return real(trace_product(AA[i][j],P[k]))
        if kind == 'baaa':
            return real(trace_product(AA[i][j],A[k]))
        if kind == 'pc':
            det = 1-x[i][j]-x[i][k]-x[j][k]+2*atom('b',i,j,k)
            return F(21,250)*det
        poly,residual = polar(tuple(sorted(labels)))
        if kind == 'pr':
            return 1 + real(trace_product(P[i],residual))
        if kind == 'pu':
            effect = times(times(poly,P[i]),poly)
            return F(5,8) * real(trace_product(plus(I,scale(P[i],-1)),effect))
        raise ValueError((kind, labels))
    return atom


def moments_for(model):
    atom = inputs()
    moments = {'const':F(1)}
    for name, factors in model['monomials'].items():
        labels = 1 + max(i for _, *label in factors for i in label)
        value = F(0)
        for draw in product(range(9), repeat=labels):
            term = F(1)
            for kind, *indices in factors:
                value_at_atom = atom(kind, *(draw[i] for i in indices))
                assert isinstance(value_at_atom, (F, Sqrt3, int))
                term *= value_at_atom
                if term == 0:
                    break
            value += term
        moments[name] = value / 9**labels

    return moments


def combine(expr, moments):
    return sum(coefficient*moments[name] for name, coefficient in expr.items())


def verify(model, moments):
    for name, bound in model['bounds'].items():
        assert not abs(moments[name]) > bound, (name,'box')
    for name, equality in model['equalities'].items():
        assert combine(equality, moments) == 0, (name,'equality')
    for name, block in model['blocks'].items():
        matrix = [[combine(expr, moments) for expr in row] for row in block]
        assert all(a == b for row,col in zip(matrix,zip(*matrix)) for a,b in zip(row,col)), (name,'symmetry')
        assert is_psd(matrix), (name,'PSD')
    return {name: combine(block[0][0], moments) for name,block in model['blocks'].items() if 'polar-failure' in name}


def verify_conditional_volume_exclusion():
    name = 'primal_certificate_075.json'
    if is_zipfile(sys.argv[0]):
        with ZipFile(sys.argv[0]) as archive:
            certificate = json.loads(archive.read(name))
    else:
        certificate = json.loads(Path(__file__).with_name(name).read_text())
    v = F(certificate['v'])
    assert v == F(3,4) and certificate['stage'] == 'combined-exact-polar-traces'
    moments = check_primal(certificate, build_model(v, certificate['stage']))
    strengthened = build_model(v, 'combined-conditional-volume')
    row = strengthened['blocks']['7b-conditional-volume-leakage'][0][0]
    value = combine(row, dict(moments, const=F(1)))
    assert value < 0
    print(f'[VERIFIED] independent rational primal at v=3/4 satisfies {certificate["stage"]}.')
    print(f'[EXCLUDED] added 7b-conditional-volume-leakage gap = {value}')


def main():
    if not __debug__:
        raise RuntimeError('assertions must be enabled')
    stage = 'combined-product'
    model = build_model(F(3,4),stage)
    tight_model = build_model(F(3,4), 'combined-polar-identity')
    moments = moments_for(tight_model)
    margins = verify(model, moments)
    print(f'[VERIFIED] {stage} at v=3/4 has an exact feasible pseudomoment assignment.')
    print(f'{len(model["bounds"])} bounds, {len(model["equalities"])} equalities, {len(model["blocks"])} PSD blocks.')
    for name, value in margins.items():
        print(f'{name} = {value}')
    for name in ('7b-polynomial-direction-identity', '7b-polynomial-direction-det-identity'):
        residual = combine(tight_model['equalities'][name], moments)
        assert residual != 0
        print(f'[EXCLUDED] added {name} residual = {residual}')
    verify_conditional_volume_exclusion()


if __name__ == '__main__':
    main()
