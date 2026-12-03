"""Generate and validate the atlas on physical effect coordinates and shape charts."""
from fractions import Fraction as F
from itertools import product, permutations
from collections import Counter
import json
from pathlib import Path
from recycle import B,V,bound,root
ROOT=Path(__file__).resolve().parent
LEFT=list(map(F,('0','.13','.30','.45','.52','.55','.57','.58','.585','.59','.595','.6')))
RIGHT=list(map(F,('.6','.605','.615','.62','.625','.64','.67','.72','.82','.92','1')))
# Thresholds are exact. These are geometric subdivisions within each residual
# extrema box, in the order shown. The last leaf is the complement of all tests.
TESTS=[
 'small_trace','almost_flag','physical_pair_collision','all_geometry_580','weight_budget',
 'pair_boundary_or_tube','conditional_recycling','archived_shape_boxes','direct_gpu_boxes',
 'archived_effect_neighborhoods','archived_joint_cell','unresolved']
def primary(r):
    l,L,h,H=r
    if 4*l+h>3 or L+4*H<3:return 'outside'
    if L<=F(13,100):return 'small_trace'
    if 1-h<=F(9,4000)*l:return 'almost_flag'
    if l>=F('.58') and H<=F('.62'):return 'all_geometry_580'
    if H<1 and l>0:
        q=bound(l,H,B if l>=F('.57') else F('.82'))
        if q is not None and q<=F(1,3):return 'weight_budget'
    return 'geometric_tests'
def children(r):
    l,L,h,H=r
    if L-l>H-h:
        m=(l+L)/2;return [(l,m,h,H),(m,L,h,H)]
    m=(h+H)/2;return [(l,L,h,m),(l,L,m,H)]
def visits(r,depth=0):
    decision=primary(r)
    if decision=='geometric_tests' and depth<8:
        # Refine the extrema projection wherever a tighter physical box can be
        # discharged. All mixed terminal boxes consult the same exact predicates.
        ls=[primary(k) for child in children(r) for k in children(child)]
        if any(t!='geometric_tests' for t in ls) or depth<2:
            for z in children(r):yield from visits(z,depth+1)
            return
    yield [*map(str,r),decision]
def leaves():
    out=[]
    for l,L in zip(LEFT,LEFT[1:]):
        for h,H in zip(RIGHT,RIGHT[1:]):
            out.extend(visits((l,L,h,H)))
    return out
def descriptions():
    return {
     'physical_domain':{'effects':'five 3x3 complex Hermitian matrices; PSD; rank <=1; sum=I3','quotient':'all common unitary conjugations and all label permutations',
        'global_chart':{'free':'First four effects, nine real Hermitian coordinates each; fifth effect is I minus their sum.',
            'order':['00','11','22','Re01','Im01','Re02','Im02','Re12','Im12'],
            'diagonal_bounds':['0','1'],'off_diagonal_component_bounds':['-1','1'],
            'constraints':'All five effects positive semidefinite and rank <= 1. The root includes all their representatives, even when the fold chart is singular.'},
        'shape':'a_i=1-c_i sorted nondecreasing; a5=2-a1-a2-a3-a4; 0<=a_i<=1; 0<=x,y<=1; all triangle inequalities for (a1,a2,x),(x,a3,y),(a4,a5,y); both independent fold phases in S1; include all singular fibers in physical effect coordinates',
        'chart_coordinates':'For an arbitrary relabeling, x^2=(a1-a2)^2+4 tr(E1 E2), y^2=(a4-a5)^2+4 tr(E4 E5). Use the physical tuple at degenerate x or y.'},
     'extrema':['L=min c_i','H=max c_i'],'threshold':'3/4',
     'cell_semantics':'Each extrema rectangle is intersected with the physical domain. Test rows in order. A successful predicate is a certified child. After every failed predicate take its logical complement. The final child is unresolved. Rectangle endpoints can occur in two closures. A frame belongs to the first containing rectangle in file order; global fallback predicates apply on every shared face.',
     'small_trace':'L<=13/100','almost_flag':'1-H<=9L/4000','physical_pair_collision':'some tr(P_i P_j)>=1799/1800',
     'all_geometry_580':{'trace_bounds':['29/50','31/50'],'visibility':'75003/100000'},
     'weight_budget':'For exact actual extrema L,H in (0,1), bound(L,H,b) <= 1/3 in recycle.py, b=1689/2000 if L>=57/100 and 41/50 otherwise. This also handles unresolved parent boxes.',
     'pair_boundary_or_tube':{'paired_trace_bounds':['29/50','31/50'],'unpaired_trace':'determined by sum three; can range from 13/25 to 17/25','pair_separation_sum_max':'1/10000','matchings':15,'formula':'(a1+a2-x)+(a4+a5-y) for any two disjoint pairs, with label 3 singleton',
        'effect_tube':'also includes any physical tuple within c_j/100 in operator norm of such an exact parallel-pair reference after common unitary and label matching'},
     'conditional_recycling':{'b_i':'1689/2000 if all four d_ij>=57/100, otherwise 41/50','d_ij':'c_j*(1+c_i*t_ij/(1-c_i)), t_ij=tr(P_i P_j)',
        'g_i':'1/sqrt(1-c_i)-1','p_i':'sqrt(1-c_i)*(1+sqrt(1-c_i))/(2+sum_h sqrt(1-c_h))',
        'W_j':'sum_{i!=j} p_i*((1/b_i-1)*d_ij/c_j+3*g_i^2*t_ij)',
        'criterion':'sum_j c_j*(W_j/3+max(0,1-1/(3*W_j))) <= 1/3'},
     'archived_shape_boxes':[{'center':['33/100','36/100','2/5','43/100','12/25','51/100'],'halfwidth':'1/100'},
        {'lower_numerators':[1117296,1479096,3891522,4476084,1237964,3986227],'denominator':8388608,'side_numerator':1},
        {'lower_numerators':[3875846,4203293,7405904,8415480,1840754,8644384],'denominator':16777216,'side_numerator':1}],
     'archived_effect_neighborhoods':[
         {'reference':'qutrit-five-global-075/case63.json','relative_radius':'1/60'},
         {'reference':'qutrit-five-global-075/fibre.json.gz; exact reference rows and pair eigenprojectors as in verify_fibre.py; arbitrary folds','relative_radius':'1/100'},
         {'reference':'verify_five_global.pyz/five_cell_nodes.json.gz; exact folded reference in five_node_check.py','relative_radius':'1/1000'},
         {'reference':'qutrit-five-joint-deletions-580/verify_obstruction_direct.pyz, direct.py reference effects','relative_radius':'1/80'}],
     'archived_joint_cell':{'reference':'qutrit-five-joint-deletions-580/verify_joint_cell.pyz','coordinates':'all five original traces and ten squared normalized complementary overlaps differ from the archive by <=1/1000000, up to relabeling'},
     'direct_gpu_boxes':'center +/- halfwidths in each of six shape coordinates, both folds arbitrary, any relabeling; listed in gpu_boxes',
     'unresolved':'Physical points in a geometric_tests leaf for which all preceding sufficient predicates fail. This is the residual of this atlas.'}
def generate(boxes):
    return {'version':1,**descriptions(),
            'terminal_children':[{'predicate':t,'pass':'certified','fail':n} for t,n in zip(TESTS,TESTS[1:])]+[{'predicate':'unresolved','status':'unresolved'}],
            'residual_patch':{'file':'obstruction.json','shape_and_phase_component_radius':'1/1000000000000','phase_grid':16,
            'reason':'The mass inequality fails even at the optimal visibilities of all five deletions. The stored direct-interpolation boxes and archived geometric regions miss the patch.'},
            'terminal_reason':{'outside':'incompatible with sum c_i=3 and the recorded extrema','geometric_tests':'Apply the predicate chain. For the residual, weight and geometric budgets are insufficient and stored direct interpolation boxes miss the frame. Both folds allowed subject to these exact exclusions.'},'test_order':TESTS,'extrema_columns':['L_lo','L_hi','H_lo','H_hi','decision'],'extrema_rectangles':leaves(),'gpu_boxes':boxes}
def check_cover(entries):
    # Independent sweep of the rectangle arrangement. Each open L strip must
    # tile the full closed H interval, and closed neighbors share every seam.
    rects=[(tuple(map(F,r[:4])),r[4]) for r in entries]
    for (l,L,h,H),tag in rects:
        assert 0<=l<L<=F(3,5)<=h<H<=1 and tag==primary((l,L,h,H))
    edges=sorted({x for (l,L,_,_),_ in rects for x in (l,L)})
    assert edges[0]==0 and edges[-1]==F(3,5)
    for a,b in zip(edges,edges[1:]):
        m=(a+b)/2
        intervals=sorted((h,H) for (l,L,h,H),t in rects if l<m<L)
        assert intervals and intervals[0][0]==F(3,5) and intervals[-1][1]==1
        assert all(x[1]==y[0] for x,y in zip(intervals,intervals[1:])),'missing or overlapping cell'
    assert all(t!='geometric_tests' for (l,L,h,H),t in rects if l>=F('.58') and H<=F('.62'))
def tube(e=F(1,10000)):
    # Clamp the same four pair weights; the previous cube permits singleton
    # traces down to .52. Defect <= separation sum, roots bounded outwards.
    assert 0<e<1
    assert 1-2*F('.42')>=F('.16') and 4*F('.38')-1>=F('.52')
    # ||w-w0|| <= sqrt(3)*e/.4 < 5e. Principal angle alignment
    # gives relative effect error <= sqrt(2/c_min)*d < 2d.
    assert 3/F('.16')<25 and 2/F('.52')<4
    rel=2*(root(e,True)+5*e)
    u=F('.708');w=F(4207,5000)
    assert (V/u)*rel<(1-V/w)/3 # traces match exactly
    assert (6*V-1)*F(1,100)<(1-V/w)/3 # unmatched traces, one-third simulator
    return e,rel
if __name__=='__main__':
    data=generate(json.loads((ROOT/'boxes.json').read_text()))
    check_cover(data['extrema_rectangles']);tube()
    (ROOT/'map.json').write_text(json.dumps(data,indent=2)+'\n')
    print(Counter(r[4] for r in data['extrema_rectangles']))
