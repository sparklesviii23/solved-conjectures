"""Exact Hall tests, orbital-norm constants and a perturbation-certified power-one primal."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
import gzip
import json
from importlib.resources import files

from . import cut_archive as cut
from . import weyl_field as w
from . import verify_rational as r
from . import verify_sic
from .shared_upper import check as shared_ceiling
from . import d2_archive
from track3 import frame_enclosure as center

HERE = files(__package__)


def read(name):
    resource = HERE.joinpath(name)
    if name.endswith('.gz'):
        return json.loads(gzip.decompress(resource.read_bytes()))
    return json.loads(resource.read_text())



def check_covariance():
    def rainbow(t):
        return len({i//3 for i in t}) == 3
    parts = [set(p) for p in w.PARTITIONS if all(rainbow(w.TRIPLES[i]) for i in p)]
    t, u = map(w.INDEX.get, ((0,3,6), (1,4,7)))
    assert len(parts) == 36
    prob = lambda event: F(sum(event(p) for p in parts), len(parts))
    assert prob(lambda p: t in p) == prob(lambda p: u in p) == F(1,9)
    assert prob(lambda p: {t,u} <= p) - F(1,9)**2 == F(5,324)


def check_polar_map():
    # Labels 0,1,2 are anchors, and the six planar angles modulo pi
    # represent the three real trine lines with multiplicity two.
    def determinant(t):
        plane = [i for i in t if i>=3]
        if len(plane)==2 and (plane[0]-3)//2 != (plane[1]-3)//2:
            return F(3,4)
        return F(0)
    ds = [determinant(t) for t in w.TRIPLES]
    weights = [ds[i]*ds[j]*ds[k] for i,j,k in w.PARTITIONS]
    assert sum(weights)>0
    m = w.marginals([v/sum(weights) for v in weights])
    assert sum(m)==3
    for t,mass in zip(w.TRIPLES,m):
        if mass:
            assert sum(i<3 for i in t)==1 and determinant(t)==F(3,4)
    # q=(2+sqrt(3))/4 is strictly below one. Matching the anchor
    # aggregate forces sum m_T eta_T=3v, then the planar deficit is 6(1-q)v.
    assert 3 < (4-2)**2


def check_subset(projectors, weights):
    masses = w.marginals([x/sum(weights) for x in weights])
    for k in range(10):
        for labels in combinations(range(9), k):
            selected = set(labels)
            cap = sum(q for q,t in zip(masses, w.TRIPLES) if selected.intersection(t))
            gap = w.sub(w.scale(w.I, cap), w.sum_matrices(projectors[i] for i in labels))
            w.check_psd(gap, labels)


def check_hesse():
    rows = [(w.Q(), w.Q(F(1)), t.scale(-1)) for t in w.OMEGA]
    rays = [row[-x:]+row[:-x] if x else row for x in range(3) for row in rows]
    projectors = [w.mat(lambda i,j: (row[i]*row[j].conjugate()).scale(F(1,2))) for row in rays]
    determinants = [w.det(tuple(rays[i] for i in t)).squared_abs()/8 for t in w.TRIPLES]
    weights = [determinants[i]*determinants[j]*determinants[k] for i,j,k in w.PARTITIONS]
    assert sum(weights) == F(567,64) and determinants.count(F(3,8)) == 72
    assert set(w.marginals([x/sum(weights) for x in weights])) == {0,F(1,24)}
    check_subset(projectors, weights)


    # Verify that averaging the polar basis produces an isotropic effect at
    # every label. The six coefficients suffice for any quadratic in S_T.
    def product(a,b):
        return w.mat(lambda i,j: w.sum_q(a[i][k]*b[k][j] for k in range(3)))
    for label,p in enumerate(projectors):
        coeff = {(a,b): w.ZERO for a in range(3) for b in range(a,3)}
        for t,d in zip(w.TRIPLES,determinants):
            if not d or label not in t:
                continue
            S = w.sum_matrices(projectors[j] for j in t)
            powers = (w.I,S,product(S,S))
            for a,b in coeff:
                term = product(product(powers[a],p),powers[b])
                if a!=b:
                    term = w.add(term,product(product(powers[b],p),powers[a]))
                coeff[a,b] = w.add(coeff[a,b],term)
        for c in coeff.values():
            parallel = w.trace_pair(c,p)
            perp = (w.trace(c)-parallel)/2
            assert c==w.add(w.scale(p,parallel-perp),w.scale(w.I,perp))
    # Squaring s^3-6s=8 sqrt(3/8) and substituting s^2=4+4 cos(pi/9).
    for c in (F(0),F(1),F(2),F(3)):
        z=4+4*c
        assert z*(z-6)**2-24 == 8*(8*c**3-6*c-1)


def check_constants():
    # E|p1-p3| integrates 2*density over p1>=p3, or use
    # p1+p3 ~ Beta(2,1), p1/(p1+p3) uniform and independent.
    endpoint = F(2,3)*F(1,2)
    # In polar coordinates on the two-level compression, the gap x-y
    # has density factor x-y on [0,1] x [-1,0]. Angular average = gap/2.
    integral = lambda power: sum(F(comb(power,j),(j+1)*(power-j+1))
                                  for j in range(power+1))
    assert integral(1) == 1
    middle = integral(2)/4
    assert endpoint == F(1,3) and middle == F(7,24)
    kappa = F(13,84)
    assert F(9,6)*kappa*middle/endpoint == F(13,64)
    assert F(13,64)**2 > F(507,12544)
    assert F(9,6)*kappa == F(13,56)


def d2_primal(data, rec):
    mats, rad = center.frame_certificate(data | {'denom': data['rays_denom']})
    p = [tuple(center.hermitian_coords(a)) for a in mats]
    dets = [r.determinant(r.add(p[i], r.add(p[j],p[k]))) for i,j,k in r.TRIPLES]
    assert all(0<=d<=1 for d in dets)
    m, griderr = r.mass_intervals(dets,'one',{})
    z = sum(dets[i]*dets[j]*dets[k] for i,j,k in r.PARTS)
    # Each true determinant differs by at most 100 rad. Products have 3
    # factors between 0 and 1. Normalization costs at most twice L1/z.
    err = griderr + 2*len(r.PARTS)*300*rad/z
    den = rec['den']
    lower, h = F(8616,10000), F(rec['h'],den)
    assert 0 < lower < h < 1
    a = lower/h
    def decode(row):
        assert len(row)==8 and all(type(x)==int for x in row)
        x,y,*off = [F(n,den) for n in row]
        return (x,y,1-x-y,*off)
    received = [r.ZERO]*9
    assert len(rec['blocks'])==84
    for labels, mass, rows in zip(r.TRIPLES,m,rec['blocks']):
        q1,q2 = map(decode,rows)
        blocks = (q1,q2,r.sub(r.I,r.add(q1,q2)))
        assert all(r.psd(q) and r.trace(q)==1 for q in blocks)
        for i,q in zip(labels,blocks):
            received[i] = r.add(received[i],r.mul(mass,q))
    residual = F(0)
    for i in range(8):
        delta = r.sub(r.add(r.mul(lower,p[i]),r.mul((1-lower)/3,r.I)),
                      r.add(r.mul(a,received[i]),r.mul((1-a)/3,r.I)))
        residual += r.sqrt_down(r.pair(delta,delta)) + F(1,10**16) + lower*rad + a*err
    floor = F(1,20)
    reached = {8}
    for _ in range(8):
        reached |= {i for i in range(9) if any(i!=j and sum(mass for t,mass in zip(r.TRIPLES,m)
                        if i in t and j in t)-err>=floor for j in reached)}
    assert len(reached)==9 and 2*residual/floor < (1-a)/3, (float(residual),float(1-a))
    bound,_ = d2_archive.check_counterexample(data,center)
    assert bound < F(623244,10**6)


def verify():
    check_covariance()
    check_polar_map()
    check_constants()
    cut.verify_cut_bound()
    check_hesse()
    weyl = read('exact_weyl.json.gz')
    p, weights = w.rational_orbit(weyl['fiducial'])
    cert = weyl['fits']['1']
    lower,upper = F(cert['lower']),F(cert['upper'])
    assert (lower,upper) == (F(789921,10**6), F(789924,10**6))
    w.verify_primal(p,weights,'1',cert,weyl['denominator'],lower)
    w.verify_dual(p,weights,'1',cert,weyl['denominator'],upper)
    check_subset(p,weights)
    verify_sic.verify()
    proposals = read('shared_refined.json')
    score = cut.shared_tuple_score(proposals)
    until,part = cut.shared_tuple_score(proposals,adaptive=True)
    assert until > F(830768,10**6) and part==((0,3,6),(1,4,7),(2,5,8))
    slope = (F(63,100) + 8*F(1187,1150))/3
    assert score > F(12417,100000)
    assert F(3,4) + score/slope > F(791914,10**6)
    assert shared_ceiling(read('shared_roofs.json')) < F(791916,10**6)
    print('B3 signed partition threshold strictly between 0.791914 and 0.791916.')
    d2_primal(read('d2.json.gz'), read('d2_blocks.json.gz'))
    print('Track 4: covariance 5/324; 512 Hall tests at v=1 on each of two frames; all-witness 13/64; equal-strength 13/56; D2 benchmark at least 0.8616 for alpha=1.')


if __name__=='__main__':
    verify()
