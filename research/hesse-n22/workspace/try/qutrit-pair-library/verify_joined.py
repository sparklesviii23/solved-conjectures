"""Exact certificate for an equal-weight Parseval frame and the full 120-basis library."""
import gzip, json, sys
from itertools import combinations
from pathlib import Path
from zipfile import ZipFile

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'qutrit-clock-84-test'/'cert'))
from verify_rescue import verify_basis
import verify_primal as r
F=r.F

def verify(data):
    P,rad=r.frame_certificate(data)
    n=data['denom']
    W=[[r.from_tokens(row,n) for row in block] for block in data['dual_cost']]
    assert len(W)==len(P)==9 and all(x==r.dagger(x) for x in W)
    rows=data['library']
    assert [tuple(z['triple']) for z in rows if 'triple' in z]==list(combinations(range(9),3))
    assert [tuple(z['pair']) for z in rows if 'pair' in z]==list(combinations(range(9),2))
    assert len(rows)==120
    def pairing(a,b):
        val=r.trace(r.dot(a,b))
        assert not val.im
        return val.re
    origin=sum(r.trace(a).re for a in W)/9
    slope=sum(pairing(a,p)/3 for a,p in zip(W,P))-origin
    norms=list(map(r.frob_up,W))
    slope-=2*rad*sum(norms)/3
    assert slope>0
    roofs=[]
    for row in rows:
        basis,error=verify_basis(P,row,rad,n)
        roofs.append(sum(max(pairing(a,q) for a in W) for q in basis)+6*max(norms)*error)
    upper=(max(roofs)-origin)/slope
    assert 0<upper<F(77128,100000)
    lower=F(77,100)
    fit=data['primal']
    assert not fit['real'] and all(row in rows or any(
        all(row.get(k)==v for k,v in src.items()) for src in rows) for row in fit['clocks'])
    r.final_bounds(fit,P,rad,F(0),lower,basis_verifier=verify_basis)
    print('120-basis threshold in [0.77000, 0.77128); all pair and clock spectra certified.')
    print('Upper bound rounded upward:',-(-upper*10**8//1)/10**8)
    return P, rad


def verify_adaptive(data, fit, P, rad):
    assert fit['real'] is False and fit['denom'] == data['denom']
    for row in fit['clocks']:
        if 'free' in row:
            assert set(row) == {'free', 'weight', 'responses'}
            assert len(row['free']) == 2 and all(len(x) == 3 for x in row['free'])
        else:
            assert any(all(row.get(k) == v for k, v in src.items())
                       for src in data['library'])

    def adaptive_basis(P, row, radius, denom):
        if 'free' in row:
            return r.rounded_basis(row['free'], denom), F(0)
        return verify_basis(P, row, radius, denom)

    lower = F(7969, 10000)
    r.final_bounds(fit, P, rad, F(0), lower, basis_verifier=adaptive_basis)
    added = sum('free' in row for row in fit['clocks'])
    print(f'Augmented library on the same frame: v >= {lower},'
          f' with {added} additional bases in a {len(fit["clocks"])}-basis simulator.')


def verify_partitions(fit, P, rad):
    n = fit['denom']
    bases = [r.rounded_basis(row, n) for row in fit['bases']]
    triples = list(combinations(range(9), 3))
    masses = [0] * len(triples)
    assert sum(w for p,w in fit['partitions']) == n
    for part, weight in fit['partitions']:
        assert len(part) == 3 and weight >= 0 and all(0 <= k < 84 for k in part)
        assert sorted(i for k in part for i in triples[k]) == list(range(9))
        for k in part:
            masses[k] += weight
    sim = [r.scale(0,r.identity()) for _ in P]
    for k, mass in enumerate(masses):
        if mass == 0:
            continue
        entries = fit['choices'][str(k)]
        assert sum(w for b,labels,w in entries) == n
        for b,labels,w in entries:
            assert 0 <= b < len(bases) and w >= 0 and sorted(labels) == list(triples[k])
            for label,q in zip(labels,bases[b]):
                sim[label] = r.add(sim[label],r.scale(F(mass*w,n*n),q))
    assert all(r.trace(x) == 1 for x in sim)
    assert r.matrix_sum(sim) == r.scale(3,r.identity())
    h = F(fit['visibility'])
    lower = F(79634,100000)
    assert lower < h <= 1
    alpha = lower/h
    budget = F(0)
    for p,s in zip(P[:8],sim[:8]):
        target = r.add(r.scale(h,p),r.scale((1-h)/3,r.identity()))
        budget += 8*alpha*(r.frob_up(r.sub(target,s))+3*h*rad)
    # The permutation correction in the proof uses at most this mass.
    assert budget < 1-alpha
    print(f'Balanced three-triple simulator on the same frame: v >= {lower}.')


def verify_volume(fit, P, rad):
    # D_T = det(Gram of three unit rays). Round its rational approximation
    # down before multiplying partition volumes to keep denominators short.
    n = fit['denom']
    bases = [r.rounded_basis(row, n) for row in fit['bases']]
    triples = list(combinations(range(9), 3))
    scale = 10**18
    volumes = {}
    for t in triples:
        i,j,k = t
        pairs = sum(r.trace(r.dot(P[a],P[b])).re for a,b in combinations(t,2))
        cyclic = r.trace(r.dot(r.dot(P[i],P[j]),P[k])).re
        value = 1-pairs+2*cyclic
        assert 0 <= value <= 1
        volumes[t] = int(scale*value)
    masses = dict.fromkeys(triples,0)
    total = 0
    for x in triples:
        if 0 not in x:
            continue
        other = set(range(9))-set(x)
        for y in combinations(sorted(other),3):
            if min(other) not in y:
                continue
            z = tuple(sorted(other-set(y)))
            w = volumes[x]*volumes[y]*volumes[z]
            total += w
            for t in (x,y,z):
                masses[t] += w
    nominal_z = F(total,scale**3)
    assert nominal_z > 1
    # Each pair trace and cyclic trace telescope. |tr X| <= 3 ||X||op.
    # Each partition product uses three factors in [0,1].
    vol_error = 100*rad+F(1,scale)
    law_error = 2*280*3*vol_error/nominal_z
    sim = [r.scale(0,r.identity()) for _ in P]
    white = r.scale(F(1,3),r.identity())
    for k,t in enumerate(triples):
        mass = F(masses[t],total)
        entries = fit['choices'].get(str(k))
        if entries is None:
            for i in t:
                sim[i] = r.add(sim[i],r.scale(mass,white))
            continue
        assert sum(w for b,labels,w in entries) == n
        for b,labels,w in entries:
            assert 0 <= b < len(bases) and w >= 0 and sorted(labels) == list(t)
            for i,q in zip(labels,bases[b]):
                sim[i] = r.add(sim[i],r.scale(mass*F(w,n),q))
    assert all(r.trace(x) == 1 for x in sim)
    assert r.matrix_sum(sim) == r.scale(3,r.identity())
    # A connected graph of co-occurrences suffices to transfer the errors.
    edge_floor = F(1,20)
    reached = {8}
    for _ in range(8):
        reached |= {i for i in range(9) if any(i != j and
                    sum(F(w,total) for t,w in masses.items() if i in t and j in t)
                    - law_error >= edge_floor for j in reached)}
    assert len(reached) == 9
    h = F(fit['visibility'])
    lower = F(78398,100000)
    assert lower < h <= 1
    alpha = lower/h
    residual = F(0)
    for p,s in zip(P[:8],sim[:8]):
        target = r.add(r.scale(h,p),r.scale((1-h)/3,r.identity()))
        residual += alpha*(r.frob_up(r.sub(target,s))+3*h*rad+law_error)
    # Each correction traverses at most eight tree edges.
    assert 48*residual/edge_floor < 1-alpha
    print(f'Prescribed determinant-weighted partitions on the same frame: v >= {lower}.')

def read_fixture(name):
    if Path(sys.argv[0]).suffix == '.pyz':
        with ZipFile(sys.argv[0]) as package:
            raw = package.read(name)
    else:
        raw = (here/name).read_bytes()
    return json.loads(gzip.decompress(raw))

if __name__=='__main__':
    data = read_fixture('joined-certificate.json.gz')
    fit = read_fixture('adaptive-certificate.json.gz')
    P, rad = verify(data)
    verify_adaptive(data, fit, P, rad)
    partitions = read_fixture('partition-certificate.json.gz')
    verify_partitions(partitions, P, rad)
    volume = read_fixture('volume-proposal.json.gz')
    verify_volume(volume, P, rad)
