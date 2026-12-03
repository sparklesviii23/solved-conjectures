"""Exact diagnostic for clipping and switching a fixed-default pair draw."""
from fractions import Fraction as F
from itertools import combinations

from inherited import inherited
from joint_kernel import (
    BETA, GATE_MIXTURE, VISIBILITY, edge, evaluate, inputs,
    plane_discriminant, plant_switch, radical,
)
from obstruction.verify_virtual import solve


def bounds(alpha, m, s, t, x, a, b):
    """Enclose the plane cost, the combined gain, and the modified charge."""
    gap = 1-x
    lo, hi = radical(plane_discriminant(x, a, b))
    plane = ((a+b-hi)/2, (a+b-lo)/2)
    cap = alpha*gap*(s+t+m)
    gain = max(0, a-gap*((1-alpha)*s+alpha*m), b-gap*((1-alpha)*t+alpha*m))
    return plane, tuple(max(gain, q-cap) for q in plane), tuple(min(q-gain, cap) for q in plane)


def show(value, upper=False):
    scaled = value*10**8
    return F(scaled.__ceil__() if upper else scaled.__floor__(), 10**8)


def check_fixtures(moment, coeffs):
    alpha = (1-VISIBILITY)/3
    for name, contact in inputs(moment):
        m = min(contact.s)
        lo, hi = F(0), F(0)
        for i, j in combinations(range(len(contact.c)), 2):
            s, t, x = contact.s[i], contact.s[j], contact.x[i][j]
            a, b = s*contact.p[i][j], t*contact.p[j][i]
            _, gain, _ = bounds(alpha, m, s, t, x, a, b)
            mass = 3*contact.w[i]*contact.w[j]
            lo, hi = lo+mass*gain[0], hi+mass*gain[1]
        assert 0 <= lo <= hi
        base, _ = evaluate(VISIBILITY, coeffs, contact, GATE_MIXTURE)
        mixed = base+GATE_MIXTURE[3]*lo
        assert mixed > 0
        print(name, "unconditional gain in", show(lo), show(hi, upper=True),
              "amended mixture >=", show(mixed))


def check_virtual(coeffs):
    v = VISIBILITY
    alpha = (1-v)/3
    n = (4, 5)
    w = (F(1801,10000), F(699,12500))
    s = (F(1617,5000), F(9587783,3495000))
    default_caps = (F(6667,10000), F(1922,10000))
    chosen = ((0,0,0,16,16), (0,0,8,21,21), (0,0,11,23,23),
              (0,1,0,0,19), (0,1,6,0,2), (0,1,11,0,19), (1,1,15,24,24))
    raw, collision, *_ = coeffs
    fields = [raw-v+3*v*collision*sum(k*p**3*t for k,p,t in zip(n,w,s)),
              *[alpha*t+s[0]*(alpha-F(1,2)+c/2) for t,c in zip(s,default_caps)],
              alpha*s[0], alpha*s[1], 2*alpha-v*s[0]/3]
    lo, hi = fields.copy(), fields.copy()
    cols, entries = [], []
    for i, j, x0, Y, Z in chosen:
        x = F(x0,24)
        gap = 1-x
        y, z = gap*F(Y,24), gap*F(Z,24)
        a, b = s[i]*y, s[j]*z
        plane, gain, charge = bounds(alpha, s[0], s[i], s[j], x, a, b)
        col = [F(0)]*7
        col[i+j] = F(1)
        lower, upper = [F(0)]*6, [F(0)]*6
        for k, l, d, e0 in ((i,j,y,z), (j,i,z,y)):
            mass = (n[l]-int(i==j))*w[l]/(1+int(i==j))
            col[3+k] += mass*x
            col[5+k] += mass*d
            aa, bb = s[k]*d, s[l]*e0
            plant = (alpha-BETA)*gap*s[l]+(BETA-(1-BETA)*x)*bb
            plant += plant_switch(alpha,x,s[k],s[l],aa,bb)
            lower[1+k] += 3*mass*(alpha*gap*s[l]-plane[1])/2
            upper[1+k] += 3*mass*(alpha*gap*s[l]-plane[0])/2
            lower[3+k] += 3*mass*plant
            upper[3+k] += 3*mass*plant
        count = n[i]*(n[j]-int(i==j))//(1+int(i==j))
        pair_mass = 3*count*w[i]*w[j]
        star, _ = edge(v, coeffs, w[i], s[i], w[j], s[j], x, y, z)
        lower[0] = upper[0] = pair_mass*star[0]
        lower[5], upper[5] = -pair_mass*charge[1], -pair_mass*charge[0]
        cols.append(col)
        entries.append((lower, upper, pair_mass, gain))
    target = [F(1)]*3+[F(1,3)-p for p in w]+[F(1,3)]*2
    mass = solve(list(zip(*cols)), target)
    assert min(mass) > 0
    bonus = F(0)
    for q, (ll, uu, pair_mass, gain) in zip(mass, entries):
        lo = [a+q*b for a,b in zip(lo,ll)]
        hi = [a+q*b for a,b in zip(hi,uu)]
        bonus += q*pair_mass*gain[0]
    mix = lambda row: (192*row[0]+6*max(row[1:3])+max(row[3:5])+row[5])/200
    assert mix(hi) < 0
    print("Seven-atom virtual measure bonus >=", show(bonus),
          "amended surrogate in", show(mix(lo)), show(mix(hi), upper=True))


def main():
    with inherited() as moment:
        from pairs import polynomials
        coeffs = polynomials(VISIBILITY)
        check_fixtures(moment, coeffs)
        check_virtual(coeffs)


if __name__ == "__main__":
    main()
