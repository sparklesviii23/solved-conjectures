"""Standard-library proof on center, corners, angles and the full continuous box."""
from pathlib import Path
import sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
import gzip,json,itertools
from fractions import Fraction as F
from chart import rows,phases,CENTER
from enclose import I,S,interval
from curvature import budget
W=F(1,100);N=10**10
P=list(itertools.combinations_with_replacement(range(5),3))
PH=[(I.box(a),I.box(b)) for a,b in phases()]
U=F(177,250);BC=F(33,40);BT=F(3,4)
def verts():
    for s in itertools.product((-1,1),repeat=6):
        yield tuple(c+j*W for c,j in zip(CENTER,s))
def positive(A):
    a,b,c,x,y,z,t,h,k=A
    return (a>0 and a*b>x*x+y*y and
            a*b*c+2*((x*h-y*k)*z+(x*k+y*h)*t)>a*(h*h+k*k)+b*(z*z+t*t)+c*(x*x+y*y))
def aggregate(record):
    total=0;acc=[[0]*9 for _ in range(5)];unit=10**9
    for t,m,*pair in record[1]:
        assert 0<=t<len(P) and m>0 and len(pair)==2
        total+=m
        slots=[[a,b,unit-a-b,*o] for a,b,*o in pair]
        slots.append([int(j<3)*unit-t-u for j,(t,u) in enumerate(zip(*slots))])
        for i,A in zip(P[t],slots):
            assert len(A)==9 and positive(A)
            for k,x in enumerate(A):acc[i][k]+=m*x
    assert total>0
    return [[x*N//(total*unit) for x in A] for A in acc]
def as_grid(x):
    x=interval(x);a=x.l*N//S
    assert x.h*N<=(a+2)*S
    return a
def effects(shape):
    parts=rows(list(map(I.box,shape)),lambda x:x.sqrt())
    def effect(a,b,z):
        re,im=z
        r=[(t+re*h,im*h) for t,h in zip(a,b)]
        return [as_grid(x*x+y*y) for x,y in r]+[as_grid(s) for i,j in itertools.combinations(range(3),2)
                for x,y in [r[i]] for h,k in [r[j]] for s in (x*h+y*k,y*h-x*k)]
    table=[[effect(a,b,z) for z in PH] for a,b in parts]
    return [[table[k][i if k<2 else j if k>2 else 0] for k in range(5)] for i,j in itertools.product(range(12),repeat=2)]
def suitable(E,M,shape,v):
    # Check D_(1/u)(D_v(E)-alpha*M) on the grid, subtracting 100/N times I.
    # E coordinate error <=2/N, M error <=1/N. Hermitian row-sum and trace
    # errors after the displayed linear map are <100/N.
    c=[1-z for z in shape[:4]]+[sum(shape[:4])-1]
    den=3000*U.numerator*v.denominator
    signal=den*v/U; inv=den/(1000*U)
    assert signal.denominator==inv.denominator==1
    sig=int(signal); inv=int(inv)
    mats=[]
    for A,B,ci in zip(E,M,c):
        noise=(den-sig)*ci*N/3
        assert noise.denominator==1
        const=[sig*x+(int(noise)-100*den if j<3 else 0) for j,x in enumerate(A)]
        shift=(inv-den//1000)*sum(B[:3])//3
        assert 3*shift==(inv-den//1000)*sum(B[:3])
        coef=[-inv*x+(shift if j<3 else 0) for j,x in enumerate(B)]
        mats.append((const,coef))
    for a in (970,950,930,910,890,870,850,830,810,790,770,750,730,710,690,670,650,630,610,590,570,550,990,995,999):
        if all(positive([x+a*y for x,y in zip(C,K)]) for C,K in mats):return a
    return 0
def read(name):return json.loads(gzip.decompress((root/name).read_bytes()))
def center_mixtures():
    data=read('nodes.json.gz')
    if 'omit' in sys.argv:data.pop()
    assert len(data)==144
    Ms=list(map(aggregate,data))
    assert all(suitable(E,M,CENTER,F(21,25)) for E,M in zip(effects(CENTER),Ms))
    return Ms
OLD=F(51847166391571926795755863957442687162550331010042333978407669389727846805475991879350279772157,233184102805738653684333554231574664061425995283062995071119296299008000000000000000000000000000000)
def main():
    Ms=center_mixtures();print('EXACT_CENTER',len(Ms),'at 21/25',flush=True)
    extra=read('corners.json.gz');used=set()
    for k,shape in enumerate(verts()):
        b=list(shape[:4])+[2-sum(shape[:4])];x,y=shape[4:]
        assert sorted(b)==b and min(b)>0 and max(b)<1
        assert all(abs(a-c)<t<a+c for a,c,t in [(b[0],b[1],x),(b[3],b[4],y),(x,y,b[2])])
        # Exact membership in previous remaining halfspaces, all affine.
        assert 1-b[4]>F(13,100) and b[0]>F(9,4000)*(1-b[4])
        assert 2-b[0]-b[1]-x>F(1,3600) and 2-b[3]-b[4]-y>F(13,180000)
        for j,(E,M) in enumerate(zip(effects(shape),Ms)):
            key=f'{k},{j}'
            if key in extra:M=aggregate(extra[key]);used.add(key)
            assert suitable(E,M,shape,BC),(k,j)
    assert len(extra)==len(used)
    for lower,den in [(1117296,8388608),(3875846,16777216)]:
        assert F(lower+1,den)<CENTER[0]-W
    gamma=F(965,1000);p=phases()
    for (a,b),(c,d) in zip(p,p[1:]+p[:1]):
        assert a*a+b*b==1 and a*d>b*c and (1+a*c+b*d)/2>gamma**2
    errors=budget(W)
    if 'flat' in sys.argv:gamma=F(9,10)
    assert BT/U*(max(errors)+(1-gamma)/2)<(1-BT/BC)/3
    volume=(2*W)**6
    print('EXACT_CORNERS',64*144,'at',BC,'extra mixtures',len(used))
    print('MAX_SPATIAL_RELATIVE_OUTWARD',float(max(errors)))
    print('EXACT_CELL',volume,'fraction of old remaining',volume/OLD,'percent',float(volume/OLD*100))
if __name__=='__main__':main()
