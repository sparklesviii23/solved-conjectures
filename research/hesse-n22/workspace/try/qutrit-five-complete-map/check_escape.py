"""Check that the entire displayed physical patch escapes this atlas."""
from fractions import Fraction as F
from itertools import permutations
from enclose import I,S
from obstruction import cell_geometry
import json,gzip,zipfile
from pathlib import Path
def old_traces(proofs):
    glob=proofs/'qutrit-five-global-075'
    r=json.loads((glob/'case63.json').read_text())['frame']
    case=[sum(F(x)**2+F(y)**2 for x,y in row) for row in r]
    def weights(data):return [sum(F(x)**2 for x in row) for row in data['frame']]
    new=weights(json.loads(gzip.decompress((glob/'fibre.json.gz').read_bytes())))
    with zipfile.ZipFile(proofs/'verify_five_global.pyz') as z:
        old=weights(json.loads(gzip.decompress(z.read('five_cell_nodes.json.gz'))))
    return [(case,F(1,60)),(new,F(1,100)),(old,F(1,1000)),
            ([F(v,100) for v in [58,62,62,58,60]],F(1,80))]
def verify(data,record,proofs):
    radius=F(1,10**12); shape=list(map(F,record['shape']))
    c,t,_=cell_geometry(shape,record['angles'],radius)
    a=[1-z for z in c];x,y=[I.box(v-radius,v+radius) for v in shape[4:]]
    for A,B,C in ((a[0],a[1],x),(x,a[2],y),(a[3],a[4],y)):
        assert min((A+B-C).l,(A+C-B).l,(B+C-A).l)>0
    assert min(v.l for v in a+c)>0 and all(p.h<q.l for p,q in zip(a,a[1:]))
    assert min(v.l for v in c)>F(13,100)*S and min(v.l for v in a)>F(9,4000)*S
    assert all(t[i][j].h<F(1799,1800)*S for i in range(5) for j in range(i))
    assert sum(v.h>=F('.57')*S and v.l<=F('.63')*S for v in c)<4
    # Archived joint cell has five original traces within 10^-6 of
    # {.58,.58,.60,.62,.62}; the smallest trace of this patch excludes it.
    assert min(v.h for v in c)<(F('.58')-F(1,10**6))*S
    refs=old_traces(proofs)
    boxes=[]
    for box in data['gpu_boxes']:
        boxes.append([(F(v)-F(h),F(v)+F(h)) for v,h in zip(box['center'],box['halfwidths'])])
    for box in data['archived_shape_boxes']:
        if 'center' in box:boxes.append([(F(v)-F(box['halfwidth']),F(v)+F(box['halfwidth'])) for v in box['center']])
        else:boxes.append([(F(n,box['denominator']),F(n+1,box['denominator'])) for n in box['lower_numerators']])
    def diagonal(i,j):
        return ((a[i]-a[j])*(a[i]-a[j])+4*c[i]*c[j]*t[i][j]).sqrt()
    for perm in permutations(range(5)):
        i,j,h,m,n=perm
        query=[a[i],a[j],a[h],a[m],diagonal(i,j),diagonal(m,n)]
        for box in boxes:
            assert any(q.h<l*S or q.l>u*S for q,(l,u) in zip(query,box))
        for tr,rad in refs:
            assert any(c[k].h<d*(1-rad)*S or c[k].l>d*(1+rad)*S for k,d in zip(perm,tr))
    # Even the optimal actual deletion levels fail here (separate dual proof).
    # All other weight-only and conditional-deletion children are weaker.
    return True
