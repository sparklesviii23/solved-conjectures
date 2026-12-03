"""Check a physical qutrit contact and all of its labeled projective roofs over Q.

Matrices use the three diagonals, then (Re, Im) of upper entries 01,02,12.
Every rational scalar is an integer or a ratio string. Run without -O.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement
import argparse
import json
from pathlib import Path

I = (1, 1, 1, 0, 0, 0, 0, 0, 0)


def projector(ray):
    assert len(ray) == 3 and all(len(z) == 2 for z in ray)
    norm = sum(a*a+b*b for a,b in ray)
    assert norm > 0
    entries = [a*a+b*b for a,b in ray]
    for j, (a,b) in enumerate(ray):
        for c,d in ray[j+1:]:
            entries.extend((a*c+b*d, b*c-a*d))
    return tuple(F(x)/norm for x in entries)


def pairing(a, b):
    return sum(x*y for x,y in zip(a[:3], b[:3])) + 2*sum(
        x*y for x,y in zip(a[3:], b[3:]))


def trace(a):
    return sum(a[:3])


def principal(a):
    x,y,z,r,s,t,u,v,w = a
    ab,ac,bc = r*r+s*s, t*t+u*u, v*v+w*w
    cycle = (r*v-s*w)*t+(s*v+r*w)*u
    return (x,y,z,x*y-ab,x*z-ac,y*z-bc,
            x*y*z-x*bc-y*ac-z*ab+2*cycle)


def independent(rows):
    m = [list(map(F, row)) for row in rows]
    for i in range(len(rows)):
        j = next((j for j in range(i,len(rows)) if m[j][i]), None)
        if j is None:
            return False
        m[i],m[j] = m[j],m[i]
        for j in range(i+1,len(rows)):
            scale = m[j][i]/m[i][i]
            m[j] = [a-scale*b for a,b in zip(m[j],m[i])]
    return True


def rational(x):
    assert isinstance(x,(str,int)) and not isinstance(x,bool)
    return F(x)


def hesse_polynomial(v):
    x = 1+2*v
    return 9*x**3-36*x**2+36*x-8


def verify(data, below_hesse=False):
    v = rational(data['upper_trial'])
    assert 0 < v < 1
    if below_hesse and v >= F(1,2) and hesse_polynomial(v) >= 0:
        raise ValueError('The trial visibility must be strictly below the exact Hesse root.')
    rays = [projector([tuple(map(rational,z)) for z in ray]) for ray in data['rays']]
    n = len(rays)
    weights = tuple(map(rational,data['contact_weights']))
    costs = [tuple(map(rational,row)) for row in data['costs']]
    assert n == len(costs) == len(weights) and n > 0
    assert all(w>0 for w in weights)
    assert all(sum(w*p[j] for w,p in zip(weights,rays))==I[j] for j in range(9))
    for a,p in zip(costs,rays):
        assert len(a)==9 and min(principal(a))>=0 and trace(a)>0 and pairing(a,p)==0
    if data.get('check_generic'):
        assert n==9 and independent(rays)
        assert all(max(principal(a)[3:6])>0 for a in costs)
    small_margin = None
    cases = list(combinations_with_replacement(range(n),3))
    certificates = data['upper_certificates']
    assert len(certificates)==len(cases)
    for slots, record in zip(cases,certificates):
        assert list(slots)==record['labels']
        y = tuple(map(rational, record['Y']))
        t = tuple(map(rational, record['t']))
        assert len(t)==3 and len(y)==9
        for label,offset in zip(slots,t):
            slack = tuple(a-b-offset*c for a,b,c in zip(costs[label],y,I))
            minors = principal(slack)
            assert min(minors[0],minors[3],minors[6])>0, slots
        assigned = sum(trace(costs[i]) for i in slots)
        margin = trace(y)+sum(t)-(1-v)*assigned/3
        assert margin>0,slots
        small_margin = margin if small_margin is None else min(margin,small_margin)
    print(f'Exact strict separation at {v}, {len(cases)} label multisets, minimum cost margin {small_margin}.')
    if 'basis_check' in data:
        case = data['basis_check']
        w = rational(case['trial'])
        basis = [projector([tuple(map(rational,z)) for z in ray]) for ray in case['columns']]
        labels = case['labels']
        assert 0<w<v and len(basis)==len(labels)==3 and all(0<=j<n for j in labels)
        assert all(sum(p[j] for p in basis)==I[j] for j in range(9))
        assigned = sum(trace(costs[i]) for i in labels)
        surplus = (1-w)*assigned/3-sum(pairing(costs[i],p) for i,p in zip(labels,basis))
        assert surplus>0
        # Display an exact, downward-rounded decimal lower bound.
        print(f'Explicit ONB passes at {w}, surplus at least {int(surplus*10**12)}/10^12.')
        if 'hesse_clearance' in case:
            clearance = rational(case['hesse_clearance'])
            basis_visibility = w+3*surplus/assigned
            assert clearance>0 and basis_visibility-clearance>F(1,2)
            assert hesse_polynomial(basis_visibility-clearance)>0
            print(f'This ONB also passes the exact Hesse root with visibility clearance > {clearance}.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', type=Path, nargs='?',
                        default=Path(__file__).with_name('rational_hesse.json'))
    parser.add_argument('--below-hesse', action='store_true',
                        help='require a strict disproof at a rational visibility below the Hesse threshold')
    args = parser.parse_args()
    verify(json.loads(args.certificate.read_text()), args.below_hesse)
