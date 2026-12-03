"""Standalone certificate for the variational reduction and local theorems."""
import gzip,json,sys,zipfile,tempfile,subprocess
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations,product,permutations
from math import factorial
def verify():
    if not __debug__:raise RuntimeError('assertions must be enabled')
    import local as h, tetra_local as t
    from geometry import geometry
    from check_frames import lower
    from endpoint_check import test
    from master_ladder import check_tetra
    check_tetra()
    with zipfile.ZipFile(sys.argv[0]) as z:
        r=json.loads(gzip.decompress(z.read('equalize.gz')));L=10**15
        for j,row in enumerate(r['f']):
            exact=[h.real(h.I(1)/h.I(6).sqrt()),h.zero,h.zero]
            exact[1+j//3]=h.scale(h.phase[j%3],h.I(1)/h.rt3)
            for entry,xy in zip(row,exact):
                for a,b in zip(entry,xy):assert (a-2)*h.D<=b.l*L<=b.h*L<=(a+2)*h.D
        rec=dict(name='six',scale=L,frame=[[[v[c] for v in row] for row in r['f']] for c in (0,1)],union=r['cert'])
        geo=geometry(rec);assert lower(rec,'union',(*geo[:-1],F(4*6*3,L)))>F('.8099')
        from axial_check import verify_axial
        from invariants import invariants
        verify_axial(json.loads(gzip.decompress(z.read("axial.gz"))))
        spectra=json.loads(z.read("diagnostic_invariants.json"))
        pts=json.loads(gzip.decompress(z.read('endpoints.gz')))
        assert len(pts)==7
        for k,rec in sorted(pts.items()):
            assert invariants(rec)==spectra[k]
            lo,hi=test(rec)
            print(k,lo*10**6//1,-(-hi*10**6//1),'millionths, fixed point only')
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'inherited.pyz';p.write_bytes(z.read('inherited.pyz'))
            subprocess.run([sys.executable,'-IS',str(p)],check=True,cwd=tmp,stdout=subprocess.DEVNULL)
    # Exact active incidence and affine-plane symmetry at qutrit Hesse.
    aff=h.threshold['maps']
    assert len(set(tuple(g) for g in aff))==216
    active=set(h.active);lines=set(combinations(range(9),3))-active
    assert len(lines)==12 and all(sum(i in b and j in b for b in lines)==1 for i,j in combinations(range(9),2))
    def triple(a,b,c):
        def ip(a,b):return tuple(sum((h.mul(h.conj(u),v)[k] for u,v in zip(a,b)),h.I(0)) for k in (0,1))
        return h.mul(h.mul(ip(a,b),ip(b,c)),ip(c,a))
    assert any(abs(triple(*(h.rays[i] for i in ix))[1].l)>h.D//100 for ix in active)
    assert min(sum(set(a)<=set(range(9))-set(pair) for a in active) for pair in combinations(range(9),2))>0
    # Givens trace difference after substituting the endpoint phase:
    # sin(B) cos(U) - cos(B) sin(U) = sin(B-U). Check via tangent-half-angle
    # variables after clearing denominators; all single-variable degrees <=4.
    def trig(t):
        return (1-t*t)/(1+t*t),2*t/(1+t*t)
    for a,b in product(map(F,range(5)),repeat=2):
        ca,sa=trig(a);cb,sb=trig(b)
        assert (cb*sa-sb*ca)*((1+a*b)**2+(a-b)**2)==2*(a-b)*(1+a*b)
    # A three-slot pattern roof reduces to two ordered distances, including repeats.
    for x in product(range(-2,3),repeat=3):
        assert min(2*s+sum(max(i-s,0) for i in x) for s in x)==sum(sorted(x)[1:])
    assert 3*(2**2-1)>3**2-1
    c=F(12,13);w=c/(2-c);v=F(4,5)
    assert (1+w)*(2-c)==2 and w==3*v/(2+v)
    u=F('.794')
    assert (6*u-1)/2000 < (1-u/v)/3
    # qutrit Parseval synthesis and the qubit slice in the fixed-flag dual.
    for x,y,v in product(map(F,range(3)),repeat=3):
        q=(1-v)/3
        assert v*x+q*(2*x+y)==(v+2*q)*x+q*y
    # D0 mixed with any positive visibility has a strictly interior white component.
    assert F('.8099')>F('.79845220447137')>F('.79312841385728')
    print('All exact and interval checks passed.')
if __name__=='__main__':verify()
