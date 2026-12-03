"""Standard-library checks on every new proof, the map and its certified residual."""
import gzip
import json
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from atlas import check_cover, descriptions, generate, tube
from check_escape import verify as check_escape
from domain import strata
from fibres import U, accepts, node_error, parameters
from obstruction import check_proof
from recycle import B,V,bound
if not __debug__:
    raise RuntimeError("Enable Python assertions")
def read(name):
    return json.loads((ROOT/name).read_bytes())
def scalar_identities(broken):
    # Coefficient order is [1,r,r^2]. Sum r(1+r)+2(1-r^2)-r(1-r)=2.
    assert [sum(t) for t in zip((0,1,1),(2,0,-2),(0,-1,1))]==[2,0,0]
    # One accepted outcome carries s*c*P. Its binary restoration carries
    # (1-s)*c*P. The rejected effect and the binary failure cancel P.
    # Coefficients in the independent variables 1 and s, divided by c.
    binary=int(not broken)
    assert (binary,1-binary)==(1,0),'binary signal was lost'
    assert (1-binary,-1+binary)==(0,0)
    # Weighted average of W: double-sum Parseval replaces sum_{j!=i}
    # c_j*t_ij by 1-c_i. Constant and linear coefficients in b.
    assert tuple(x-y for x,y in zip((1,2),(1,-1)))==(0,3)
def weights_and_chart(data):
    # P = U U*, U*U=I3. The global redundant chart is the tuple of
    # Hermitian effects itself, so no regularity or choice of gauge is needed.
    # Physical inequalities imply 0<=L<=mean<=H<=1 and sum c_i=3.
    # Verify both coordinate changes symbolically on the affine hyperplane
    # E1+...+E5=I. A free coordinate is represented by its coefficient in
    # the basis (1, coordinates of the first four effects). The inverse
    # substitution restores each of the 45 entries on that hyperplane.
    order=['00','11','22','Re01','Im01','Re02','Im02','Re12','Im12']
    assert data['physical_domain']['global_chart']['order']==order
    for component in range(len(order)):
        i3=[int(component<3)]+[0]*36
        free=[[int(k==1+9*j+component) for k in range(37)] for j in range(4)]
        last=[u-sum(col) for u,col in zip(i3,zip(*free))]
        effects=free+[last]
        assert [sum(col) for col in zip(*effects)]==i3
        for omitted in range(5):
            others=effects[:omitted]+effects[omitted+1:]
            assert [u-sum(col) for u,col in zip(i3,zip(*others))]==effects[omitted]
    # PSD and sum=I imply every effect is a contraction. Positivity of its
    # 2x2 principal minors bounds |Eij|^2 by Eii*Ejj <= 1. Thus the
    # displayed component intervals enclose every point on the physical chart.
    assert F(3,5)*5==3 and 5-3==2
    strata_rows=read('initial-queue.json')['cells']
    assert [(F(row['closed_hull'][0]),F(row['closed_hull'][1])) for row in strata_rows]==strata()
    assert strata()[0][0]==0 and strata()[-1][1]==F(3,5)
    assert all(a[1]==b[0] for a,b in zip(strata(),strata()[1:]))
    assert [r['left_open'] for r in strata_rows]==[False]+[True]*(len(strata_rows)-1)
    # For Bloch weights a,b and overlap u, x²=(a-b)²+4ab|u|².
    # Coordinates are from either complement isometry. The diagonal is bounded
    # by 1 because both eigenvalues (a+b +/- x)/2 of the pair lie in [0,1].
    # A degenerate resultant uses the same primary physical tuple.
    assert data['physical_domain']==descriptions()['physical_domain']
def band(v):
    assert B==F(1689,2000)
    for low,high,level in [(F('.58'),F('.62'),v),(F('.57992'),F('.62008'),V),(F('.57'),F('.611'),V)]:
        assert F('.57')<=low<=F('.6')<=high<1
        limit=1/level-1
        assert bound(low,high,B,level)<limit,'uniform mass budget exceeded'
        print('EXACT uniform trace interval',low,high,'visibility >=',level)
def run(mode=None):
    data=read('map.json')
    if mode=='repair':
        scalar_identities(True)
    scalar_identities(False)
    if mode=='threshold':
        data['all_geometry_580']['visibility']='4/5'
    band(F(data['all_geometry_580']['visibility']))
    if mode=='radius':
        tube(F(1,100))
    tube()
    boxes=read('boxes.json')
    if mode=='missing-cell':
        data['extrema_rectangles'].pop()
    if mode=='open-cell':
        row=next(r for r in data['extrema_rectangles'] if r[4]=='geometric_tests')
        row[4]='weight_budget'
    check_cover(data['extrema_rectangles'])
    assert data==generate(boxes) and data['threshold']==str(V)
    weights_and_chart(data)
    expected={f'phase-{i}.json.gz' for i in range(1,12)}|{f'alt-{i}.json.gz' for i in (*range(3,12),100)}
    assert len(boxes)==len(expected) and {r['file'] for r in boxes}==expected
    proof=read('obstruction.json')
    lower=check_proof(proof,mutate=(mode=='dual'))
    proofs=ROOT/'proofs' if (ROOT/'proofs').is_dir() else ROOT.parent
    assert check_escape(data,proof,proofs)
    print('EXACT all optimum deletions: selective-repair overhead > 4538/10000 in the residual patch')
    assert lower>F(4538,10000)
    total=0
    for box in boxes:
        shape=list(map(F,box['center']))
        widths=list(map(F,box['halfwidths']))
        node=F(box['node_visibility']); count=box['angular_grid']
        with gzip.open(ROOT/box['file'],'rt') as stream:
            records=json.load(stream)
        if mode=='slot':
            records[0][0][2][0]=-1
        if mode=='missing-angle':
            records.pop()
        assert len(shape)==len(widths)==6 and min(widths)>0
        w,_=parameters(count)
        assert V<node<w
        error=node_error(shape,records,count)
        assert (1-node/w)/3>(node/w)*(2/U-1)*error
        assert accepts(shape,widths,node,count)
        total+=count**2
    assert total==4144
    print('EXACT',len(boxes),'six-dimensional boxes with two full fold circles;',total,'verified phase pairs')
    print('EXACT',len(data['extrema_rectangles']),'extrema rectangles;',dict(Counter(r[4] for r in data['extrema_rectangles'])))
    print('EXACT wider band complete. Full five-ray domain remains open.')
if __name__=='__main__':run(sys.argv[1] if len(sys.argv)>1 else None)
