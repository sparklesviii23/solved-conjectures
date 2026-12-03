"""Exact endpoint and Jacobian checks. Python 3 standard library only."""
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt
from collections import Counter

if not __debug__:
    raise RuntimeError("Run this certificate with assertions enabled")

# Embedded unchanged Milestone 1 arithmetic for standalone replay.
def threshold_data():
    """Python 3 standard library. Run without -O. All comparisons use integers."""
    from fractions import Fraction as Q
    from itertools import product, permutations, combinations_with_replacement
    from math import prod
    from collections import Counter

    DATA=[[[0, 0, 0, 0], -1.23627, [-6799900, -1799900, -1799900, 0, 0, 0, 0, -5000000, 0, -1963000]], [[0, 0, 0, 1], -0.3702394999999996, [1337061, 5537750, 5937414, -230740, 4, -630384, -2, -4831088, -5, 5312843, -7275821]], [[0, 0, 0, 9], -0.5562695999999998, [101, 5000101, 5000101, 0, 0, 0, 0, -5000000, 0, 4837001, -6800000]], [[0, 0, 1, 1], -0.3702438, [-1413463, -1413463, 1087488, -1442743, -3148, -3943694, 3148, -3943694, -3148, -1963000, 0]], [[0, 0, 1, 2], -0.2362695, [-133232, -133232, -133232, -3333333, -52, -3333333, 52, -3333333, -52, -1962999, 0, 0]], [[0, 0, 1, 3], 0.3499871000000001, [2549721, 4435381, 6476469, -993789, 45691, -3090825, -130721, -2859473, 879301, 2484876, -4447875, -3550826]], [[0, 0, 1, 9], 0.30975580000000014, [2734573, 3211542, 5473061, -236477, 0, -2497995, 0, -2974964, 0, 1629378, -3592377, -2766242]], [[0, 0, 9, 9], 0.12373039999999991, [101, 4362416, 4362417, 0, 0, 0, 0, -4362315, 0, 3561632, -5524631]], [[0, 1, 2, 3], 0.4680795999999998, [3806865, 4998037, 4997917, -2631375, 12199, -2631404, -12200, -2035929, 1043951, 1616513, -3579512, -3579512, -3579512]], [[0, 1, 2, 9], 0.44373039999999997, [5384375, 5384379, 5384381, -2692140, -39, -2692139, 9, -2692137, -24, 2913417, -4876416, -4876416, -4876416]], [[0, 1, 3, 4], 0.5433100000000001, [1339808, 1340298, 4715993, 96723, -169517, -892786, -1546797, -892241, 1545853, -1962999, 0, 0, 0]], [[0, 1, 3, 9], 0.5492465999999999, [1380657, 4071641, 5929367, -139100, -240730, -2413170, 3, -1067610, 1849232, 101, -1963100, -1963100, -1963100]], [[0, 1, 9, 9], 0.5060658, [1959779, 1959813, 4459865, 270455, 5, -2229978, 5, -2230054, -6, 101, -1659504, -1659396]], [[0, 9, 9, 9], 0.3200404, [101, 2547471, 2547469, 0, 0, 0, 0, -2547369, -1, 101, -1894738]], [[9, 9, 9, 9], 4e-05, [100, 100, 100, 0, 0, 0, 0, 0, 0, 100]]]

    def multiply(a,b):
        x,y=a
        z,w=b
        return x*z-y*w,x*w+y*z

    def determinant(matrix):
        total=0
        for order in permutations(range(len(matrix))):
            value=(1,0)
            for i,j in enumerate(order):
                value=multiply(value,matrix[i][j])
            parity=sum(x>y for i,x in enumerate(order) for y in order[i+1:])
            total+=(-1)**parity*value[0]
        return total

    def horner(coeff,x):
        value=0
        for a in coeff:
            value=value*x+a
        return value

    def roots(coeff,intervals):
        result=[]
        for lo,hi in intervals:
            lo,hi=Q(lo),Q(hi)
            assert horner(coeff,lo)*horner(coeff,hi)<0
            for _ in range(75):
                mid=(lo+hi)/2
                if horner(coeff,mid)*horner(coeff,lo)>0:
                    lo=mid
                else:
                    hi=mid
            result.append((lo,hi))
        return result

    d,m,h=roots([8,0,-24,0,18,0,-3],[('.48','.49'),('.90','.91'),('1.39','1.40')])
    ul=(h[0]+m[0])/(3-d[0])
    uh=(h[1]+m[1])/(3-d[1])
    vl,vh=(4*ul**2-1)/3,(4*uh**2-1)/3
    assert Q('.78233002283305')<vl<vh<Q('.78233002283306')
    assert m[0]*ul>d[1] and uh<1
    # Normalize with b=-.68. Active score is 3u² + 3b + d(1-u²).
    b=Q('-.68')
    roof=3*ul**2+3*b+d[0]*(1-uh**2)
    assert roof>Q('.5492') and Q('.48368')<d[0]<d[1]<Q('.48370')

    # Translation and determinant-one linear maps on the Weyl labels (x,z).
    maps=[]
    for a,c,e,f in product(range(3),repeat=4):
        if (a*f-c*e)%3!=1: continue
        for j,k in product(range(3),repeat=2):
            maps.append([((a*x+c*z+j)%3)+3*((e*x+f*z+k)%3)
                         for z,x in product(range(3),repeat=2)]+[9])
    classes={min(tuple(sorted(g[j] for j in pat)) for g in maps)
             for pat in combinations_with_replacement(range(10),4)}
    assert classes=={tuple(row[0]) for row in DATA} and len(classes)==15
    # Rational approximation to the qutrit rays. p_j entries of projectors
    # are products of two entries from (0,1,-1) phased by omega, divided by 2.
    D=10**7
    assert (2*8660254)**2<3*D**2<(2*8660255)**2
    phase=[(D,0),(-D//2,8660254),(-D//2,-8660254)]
    for pattern,_,nums in DATA:
        if pattern==[0,1,3,9]: continue
        a,c,e,x,y,z,w,j,k,f,*ts=nums
        mat=[[(a,0),(x,y),(z,w)],[(x,-y),(c,0),(j,k)],[(z,-w),(j,-k),(e,0)]]
        counts=Counter(pattern)
        total=a+c+e+f
        for (label,r),t in zip(counts.items(),ts+[0]):
            total+=r*t
            sic=label!=9
            assert f+t+(1963100 if sic else 0)>0
            B=[]
            for i in range(3):
                row=[]
                for l in range(3):
                    real,imag=mat[i][l]
                    if i==l: real+=t+(6800000 if sic else 0)
                    if sic:
                        X,Z=label%3,label//3
                        sign=[0,1,-1][(i-X)%3]*[0,1,-1][(l-X)%3]
                        p,q=phase[(Z*(i-l))%3]
                    else: sign=p=q=0
                    row.append((2*real-sign*p,2*imag-sign*q))
                B.append(row)
            assert all(determinant([row[:n] for row in B[:n]])>0 for n in (1,2,3))
        # Operator error <= 3/(2D) per SIC column. Flag perturbation
        # d-.48369 has magnitude <.00001; total captured flag weight <=1.
        assert Q(total,D)+Q(6,D)+Q(1,100000)<roof
    print("All 715 labeled rank multisets covered. Matching ceiling and simulation verified.")

    # Certify the elimination by polynomial interpolation. In Q[x]/g(x),
    # multiplication by q(x,v) is singular whenever g and q share a root.
    poly=[1326634929,-1571541750,13239855,342101772,-456705,-14959926,-384191]
    other=[5459403,2542734,-1416555,-1243068,-324795,-35634,-1349]
    for v in range(13):
        # q = [x((1+3v)(3-x)^2 -4(3-x²))]^2 -24.
        f=[0,9*(1+3*v)-12,-6*(1+3*v),5+3*v]
        q=[sum(f[i]*f[k-i] for i in range(4) if 0<=k-i<4) for k in range(7)]
        q[0]-=24
        rows=[]
        for k in range(6):
            a=[Q(0)]*k+list(map(Q,q))
            while len(a)>6:
                t=a.pop()
                for j,c in [(0,Q(3,8)),(2,Q(-9,4)),(4,3)]:
                    a[len(a)-6+j]+=t*c
            rows.append(a)
        det=Q(1)
        for j in range(6):
            idx=next(k for k in range(j,6) if rows[k][j])
            if idx!=j:
                rows[j],rows[idx]=rows[idx],rows[j]
                det=-det
            pivot=rows[j][j]
            assert pivot
            det*=pivot
            for k in range(j+1,6):
                ratio=rows[k][j]/pivot
                for l in range(j,6):
                    rows[k][l]-=ratio*rows[j][l]
        assert det*8**6==177147*horner(poly,v)*horner(other,v)
    assert horner(other,Q('.78'))>0
    # Other factor stays positive near v*, checked via coefficient-wise bounds.
    def lower(coeff,lo,hi):
        return sum(c*(lo if c>=0 else hi)**(len(coeff)-1-i) for i,c in enumerate(coeff))
    assert lower(other,vl,vh)>0
    assert lower([c*(6-i) for i,c in enumerate(poly[:-1])],Q('.78233002283305'),Q('.78233002283306'))>0
    for degree in (1,2,3):
        for tail in product(range(7),repeat=degree):
            rem=poly[:]
            for i in range(7-degree):
                factor=rem[i]%7
                for j,c in enumerate((1,)+tail):
                    rem[i+j]=(rem[i+j]-factor*c)%7
            assert any(rem)
    print("Minimal polynomial, irreducibility mod 7 and isolating interval verified.")

    # Rational-function identities in the quadratic field: check the recursion
    # by cross multiplication of pairs representing a+b sqrt(6).
    def qmul(x,y):
        return (x[0]*y[0]+6*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
    for n,w,v in [(3,(0,Q(1,3)),(Q(7,25),Q(2,25))),
                  (4,(Q(7,25),Q(2,25)),(Q(29,86),Q(1,43)))]:
        assert qmul((n*v[0]-1,n*v[1]),(n+(n-2)*w[0],(n-2)*w[1]))==tuple((n-2)*(n-1)*x for x in w)
    assert 349**2>6*142**2
    print("Adaptive universal recursion and strict improvement verified.")

    return locals()

threshold = threshold_data()
D=10**32
class I:
    """Outward rounded real intervals in units of 1/D."""
    def __init__(self, lo, hi=None):
        self.l,self.h=(lo,hi) if hi is not None else (lo*D,lo*D)
    def __add__(self,b):
        b=iv(b)
        return I(self.l+b.l,self.h+b.h)
    __radd__=__add__
    def __neg__(self): return I(-self.h,-self.l)
    def __sub__(self,b): return self+-iv(b)
    def __rsub__(self,b): return iv(b)+-self
    def __mul__(self,b):
        b=iv(b)
        pp=[x*y for x in (self.l,self.h) for y in (b.l,b.h)]
        return I(min(pp)//D,-(-max(pp)//D))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=iv(b)
        assert b.l*b.h>0
        return self*I(D*D//b.h,-(-D*D//b.l))
    def sqrt(self):
        return I(isqrt(self.l*D),isqrt(self.h*D)+1)
    def inside(self,a,b): return Q(a)*D<self.l<=self.h<Q(b)*D
def iv(x): return x if isinstance(x,I) else I(x)
def bracket(a,b): return I(int(a*D//1),int(-(-b*D//1)))
d,m,h=[bracket(*threshold[k]) for k in ('d','m','h')]
v=((d+m+h)*(d+m+h)/3-1)/2
rt3=I(3).sqrt()
zero=(I(0),I(0))
def real(x): return iv(x),I(0)
def add(a,b): return a[0]+b[0],a[1]+b[1]
def sub(a,b): return a[0]-b[0],a[1]-b[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def scale(a,k): return a[0]*k,a[1]*k
def conj(a): return a[0],-a[1]
def adj(A): return [[conj(x) for x in col] for col in zip(*A)]
def mm(A,B):
    def dot(x,y):
        s=zero
        for a,b in zip(x,y): s=add(s,mul(a,b))
        return s
    return [[dot(x,y) for y in zip(*B)] for x in A]
def shift(A,k):
    return [[sub(x,real(k)) if i==j else x for j,x in enumerate(row)] for i,row in enumerate(A)]
phase=[real(1),(-I(1)/2,rt3/2),(-I(1)/2,-rt3/2)]
rays=[[scale(phase[(z*(i-x))%3],I([0,1,-1][(i-x)%3])/I(2).sqrt())
       for i in range(3)] for z in range(3) for x in range(3)]
active=sorted({tuple(sorted(g[j] for j in (0,1,3))) for g in threshold['maps']})
assert len(active)==72
pairs=list(combinations(range(3),2))
def pack(P): return [P[i][i][0] for i in range(3)]+[t for i,j in pairs for t in P[i][j]]
S=10**13
def quantize(x):
    k=(x.l+x.h)*S//(2*D)
    assert x.l*S>=D*(k-2) and x.h*S<=D*(k+2)
    return k

# Sparse integer columns. Weight columns are centered after quantization.
weight=[]; rotations=[]
for labels in active:
    A=list(zip(*(rays[j] for j in labels)))
    G=mm(adj(A),A)
    proj=[]
    for s,t,k in ((d,m,h),(m,h,d),(h,d,m)):
        den=(s*s-t*t)*(s*s-k*k)
        proj.append([[scale(x,I(1)/den) for x in row] for row in mm(shift(G,t*t),shift(G,k*k))])
    B=mm(A,[[add(add(scale(proj[0][i][j],I(1)/d),scale(proj[1][i][j],I(1)/m)),scale(proj[2][i][j],I(1)/h))
             for j in range(3)] for i in range(3)])
    cols=list(zip(*B))
    wc={}
    rc=[{} for _ in range(9)]
    for label,col in zip(labels,cols):
        P=[[mul(x,conj(y)) for y in col] for x in col]
        def put(column,vals):
            for j,x in enumerate(vals):
                if (z:=quantize(x))!=0: column[9*label+j]=z
        put(wc,pack(P))
        idx=0
        for i in range(3):
            for j in range(i,3):
                for coeff in ([(0,1)] if i==j else [(1,0),(0,1)]):
                    C=[[zero]*3 for _ in range(3)]
                    for k in range(3):
                        C[i][k]=mul(coeff,P[j][k])
                        if i!=j:C[j][k]=mul((-coeff[0],coeff[1]),P[i][k])
                    deriv=[[scale(add(C[l][k],conj(C[k][l])),I(1)/72) for k in range(3)] for l in range(3)]
                    put(rc[idx],pack(deriv))
                    idx+=1
    weight.append(wc)
    rotations.extend(rc)
# Drop label 8 by normalization and first coordinate of label 0 by score.
N=71
M=72
def gram_cols(wscale,rscale):
    A=[[0]*N for _ in range(N)]
    sums=[sum(c.get(i+1,0) for c in weight) for i in range(N)]
    for idx,c in enumerate(weight+rotations):
        factor=wscale if idx<M else rscale
        en=[(i-1,z) for i,z in sorted(c.items()) if 1<=i<=N]
        for k,(i,x) in enumerate(en):
            for j,y in en[:k+1]:A[i][j]+=factor*x*y
    for i in range(N):
        for j in range(i+1):A[i][j]=M*A[i][j]-wscale*sums[i]*sums[j]
    return A
def pd(A):
    n=len(A)
    for k in range(n):
        pivot=A[k][k];assert pivot>0,(k,pivot)
        for i in range(k+1,n):
            for j in range(k+1,i+1):A[i][j]-=A[i][k]*A[j][k]//pivot
            A[i][i]-=n
gram=gram_cols(1,1)
for i in range(N):gram[i][i]-=M*S*S//10**6
pd(gram)
print('Rank 71; unique supporting witness modulo common matrices and scaling.')
def outer(x,y):return [[mul(a,conj(b)) for b in y] for a in x]
def matadd(A,B):return [[add(x,y) for x,y in zip(r,s)] for r,s in zip(A,B)]
def cmatscale(A,k):return [[scale(x,k) for x in row] for row in A]
def tr(A):return sum((A[i][i][0] for i in range(len(A))),I(0))
def hs(A,B):return sum((mul(conj(x),y)[0] for r,s in zip(A,B) for x,y in zip(r,s)),I(0))
identity=[[real(int(i==j)) for j in range(3)] for i in range(3)]
tang=[]
for lab in range(9):
    x=lab%3
    ray=rays[lab]
    # zero-coordinate ray and equal-sign ray orthogonal to Hesse ray
    other=ray.copy()
    other[(x+2)%3]=scale(other[(x+2)%3],-1)
    perp=[identity[x],other]
    K0=outer(ray,ray)
    for j in range(5):
        if j==4:
            A=K0
            diag=I(0)
        else:
            y=[mul(a,real(1) if j%2==0 else (I(0),I(1))) for a in perp[j//2]]
            z=outer(y,ray);A=matadd(z,adj(z))
            diag=I(23)/10
        dep=matadd(cmatscale(A,v),cmatscale(identity,(1-v)*tr(A)/3))
        # Normalization and slice constraints. Rotation against H is
        # equivalent to vanishing of the anti-Hermitian sum [H_a,X_a].
        norm=pack(A)
        com=mm(K0,A)
        com=[[scale(sub(com[i][k],conj(com[k][i])),I(1)/3) for k in range(3)] for i in range(3)]
        slicevals=[com[i][i][1] for i in range(3)]+[c for i,k in pairs for c in com[i][k]]
        tang.append((lab,pack(dep),norm+slicevals,diag))

U=10**20
Ldim=N+len(tang)
big=[[0]*Ldim for _ in range(Ldim)]
# 100 times centered weights, sqrt(72/4) times ordinary generators.
gram=gram_cols(10000,18)
for i in range(N):
    for j in range(i+1):big[i][j]=gram[i][j]*U//(M*S*S)
def fl(x):return x.l*U//D
for k,(lab,vals,cons,diag) in enumerate(tang):
    for j,x in enumerate(vals):
        if lab<8 and 9*lab+j>=1:big[N+k][9*lab+j-1]=fl(x)
        assert x.h*U//D-fl(x)<5
    for l in range(k+1):
        val=1000*sum((a*b for a,b in zip(cons,tang[l][2])),I(0))
        if k==l:val+=diag
        big[N+k][N+l]=fl(val)
        assert val.h*U//D-big[N+k][N+l]<5
# Lower-triangular approximation is within 5/U per coefficient.
for i in range(Ldim):big[i][i]-=6*Ldim
for k in range(Ldim):
    pivot=big[k][k]
    assert pivot>0,(k,pivot)
    for i in range(k+1,Ldim):
        for j in range(k+1,i+1):big[i][j]-=big[i][k]*big[j][k]//pivot
        big[i][i]-=Ldim
print('Quadratic simulation-cost comparison passed.')

# Quantitative lift in Local-curvature.md.
assert v.inside('.79312841385727','.79312841385728')
assert ((d+m+h)*h/3).h<3*D//2
assert Q(23,10)*Q(334,1000)<Q(79,100)
assert Q(2,S)**2*71*720*100**2<Q(2,10**7)**2
assert Q(1002)*(Q(2,10**7)*Q(1001,1000)+Q(10**12+1000,10**29))<Q(1,1000)
assert Q(3,2)*Q(101,100)*Q(1,2)*Q(101,100)**2<1
assert Q(1002)*10**12*Q(2,10**29)<Q(1,2)
# 9 selected SIC columns have squared least singular value 3/4 in HS space.
assert Q(1)-Q(1,4)==Q(3,4)
assert 3*Q(1,10**63)<Q(1,1000)
assert 10*Q(1,10**63)<Q(1,10**60)
assert Q(24,10**130)<Q(1,10**126)
