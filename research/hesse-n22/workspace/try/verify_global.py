"""Global WH cover and universal simulator certificates. Python standard library only."""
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
u=(h+m)/(3-d)
v=(4*u*u-1)/3
K=d+(3-d)*u*u
bmid=I(-17)/25
# Eigenvalues of the cap frame operator: (x-1)(2x²-6x+3)/2.
rt3=I(3).sqrt()
cap=(1+((3+rt3)/2).sqrt()+((3-rt3)/2).sqrt())/2
bmin=1+rt3/2-K
bmax=K-d-cap*cap
assert bmin.inside('-.724','-.722') and bmax.inside('-.675','-.673')
assert (bmid-bmin).l>0 and (bmax-bmid).l>0
for b in [bmin,bmax]:
    c=(1-v)*(1+4*b+d)/4
    assert (v*(1+b)+c).l>D//10 and (-(v*(b+d)+c)).l>D//10
    for pat,_,nums in threshold['DATA']:
        if pat in [[0,1,3,9],[0,1,9,9],[0,1,3,4]]: continue
        counts=Counter(pat)
        old=(sum(nums[j] for j in [0,1,2,9])+sum(r*t for r,t in zip(counts.values(),nums[10:])) )
        upper=I(old+6)/10**7+I(1)/10**5+(4-counts[9])*(b-bmid)
        assert (K+3*b-upper).l>0
print('Both endpoints and both score-loss constants 1/430 passed.')

# Pairs of real intervals for complex arithmetic.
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
pairs=list(combinations(range(4),2))
def pack(P): return [P[i][i][0] for i in range(4)]+[t for i,j in pairs for t in P[i][j]]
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
    B=mm(A,[[add(add(scale(proj[0][i][j],u/d),scale(proj[1][i][j],I(1)/m)),scale(proj[2][i][j],I(1)/h))
             for j in range(3)] for i in range(3)])
    for sign in (-1,1):
        cols=list(zip(*(B+[[scale(x,sign*(3*(1-u*u)).sqrt()) for x in proj[0][0]]])))
        wc={}
        rc=[{} for _ in range(16)]
        for label,col in zip(labels,cols):
            P=[[mul(x,conj(y)) for y in col] for x in col]
            def put(column,vals):
                for j,x in enumerate(vals):
                    if (z:=quantize(x))!=0: column[16*label+j]=z
            put(wc,pack(P))
            idx=0
            for i in range(4):
                for j in range(i,4):
                    for coeff in ([(0,1)] if i==j else [(1,0),(0,1)]):
                        C=[[zero]*4 for _ in range(4)]
                        for k in range(4):
                            C[i][k]=mul(coeff,P[j][k])
                            if i!=j:C[j][k]=mul((-coeff[0],coeff[1]),P[i][k])
                        deriv=[[scale(add(C[l][k],conj(C[k][l])),I(1)/144) for k in range(4)] for l in range(4)]
                        put(rc[idx],pack(deriv))
                        idx+=1
        weight.append(wc)
        rotations.extend(rc)
# Gram of rows 2..143, formed in units 1/(144*S²). Center weights by
# orthogonally projecting the weight domain onto its sum-zero subspace.
N=142
gram=[[0]*N for _ in range(N)]
sums=[sum(c.get(i+2,0) for c in weight) for i in range(N)]
for c in weight+rotations:
    entries=[(i-2,z) for i,z in sorted(c.items()) if i>=2]
    for k,(i,x) in enumerate(entries):
        for j,y in entries[:k+1]: gram[i][j]+=x*y
for i in range(N):
    for j in range(i+1):
        gram[i][j]=144*gram[i][j]-sums[i]*sums[j]
    gram[i][i]-=144*S*S//10**6
# Certified positive Schur complements by downward matrix rounding.
# Entrywise rounding error <1 unit costs at most N units times identity.
for k in range(N):
    pivot=gram[k][k]
    assert pivot>0
    for i in range(k+1,N):
        for j in range(k+1,i+1):
            gram[i][j]-=gram[i][k]*gram[j][k]//pivot
        gram[i][i]-=N
assert Q(2,S)**2*N*(144*17)<Q(1,10**6)**2
print('Rank 142. Retained-coordinate sigma > 0.000999.')

# Quadratic comparison for centered POVM perturbations. Columns of B give
# the depolarized linear parts (one scalar and six off-line coordinates).
# The bottom matrix C pays for these via leakage and linear constraints.
def outer(x,y):return [[mul(a,conj(b)) for b in y] for a in x]
def matadd(A,B):return [[add(x,y) for x,y in zip(r,s)] for r,s in zip(A,B)]
def cmatscale(A,k):return [[scale(x,k) for x in row] for row in A]
def tr(A):return sum((A[i][i][0] for i in range(len(A))),I(0))
def hs(A,B):return sum((mul(conj(x),y)[0] for r,s in zip(A,B) for x,y in zip(r,s)),I(0))
identity=[[real(int(i==j)) for j in range(4)] for i in range(4)]
tang=[]
for lab in range(10):
    if lab==9:
        ray=[real(0)]*3+[real(1)]
        perp=identity[:3]
    else:
        x=lab%3
        ray=rays[lab]+[zero]
        # zero-coordinate ray and equal-sign ray orthogonal to Hesse ray
        other=ray.copy()
        other[(x+2)%3]=scale(other[(x+2)%3],-1)
        perp=[identity[x],other,identity[3]]
    K0=outer(ray,ray)
    for j in range(7):
        if j==6:
            A=K0
            diag=I(0)
        else:
            y=[mul(a,real(1) if j%2==0 else (I(0),I(1))) for a in perp[j//2]]
            z=outer(y,ray);A=matadd(z,adj(z))
            diag=(I(9)/100 if lab==9 else (I(2) if j<4 else I(28)/100))
        dep=matadd(cmatscale(A,v),cmatscale(identity,(1-v)*tr(A)/4))
        # Normalization and slice constraints. Rotation against H is
        # equivalent to vanishing of the anti-Hermitian sum [H_a,X_a].
        norm=pack(A)
        com=mm(K0,A)
        com=[[scale(sub(com[i][k],conj(com[k][i])),I(1) if lab==9 else I(1)/3) for k in range(4)] for i in range(4)]
        slicevals=[com[i][i][1] for i in range(4)]+[c for i,k in pairs for c in com[i][k]]
        tang.append((lab,pack(dep),norm+slicevals,diag))

# Assemble a Schur certificate with exact interval entries. Upper block is
# the simulation covariance with cheap weights and individual flag phases.
# Quantized derivative columns are within 2/S. Instead of an ill-conditioned
# entrywise Gram perturbation, transfer the right inverse by a small residual
# correction using the previously proved full-rank estimate.
Ldim=N+len(tang)
big=[[0]*Ldim for _ in range(Ldim)]
U=10**20
def fl(x):return x.l*U//D
for idx,c in enumerate(weight+rotations):
    fac=100**2 if idx<144 else 144*(10000 if (idx-144)%16==15 else 0)
    # regular rotation budget a²=1/5. Accumulate in units of 1/(720 S²).
    factor=720*fac if idx<144 else 720*fac+144*144
    ent=[(i-2,z) for i,z in sorted(c.items()) if i>=2]
    for k,(i,x) in enumerate(ent):
        for j,y in ent[:k+1]:big[i][j]+=factor*x*y
for i in range(N):
    for j in range(i+1):
        big[i][j]=(big[i][j]-50000*sums[i]*sums[j])*U//(720*S*S)
for k,(lab,vals,cons,diag) in enumerate(tang):
    for j,x in enumerate(vals):
        if lab<9 and 16*lab+j>=2:big[N+k][16*lab+j-2]=fl(x)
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

# Uniform constants for the quantitative lifting argument in Ridge-local.md.
rho=Q(1,10**60)
rootL=Q(1,10**29)
assert 10*rho<rootL**2
assert 500000*rootL**2<Q(1,1000)
assert Q(2,S)**2*142*2592*1200**2<Q(2,10**7)**2
assert Q(1,1002)<Q(999,10**6)
assert Q(1002)*(Q(2,10**7)*Q(1001,1000)+(100+10**8)*rootL)<Q(1,1000)
assert 1002*10**8*2*rootL<Q(1,2)
assert 100*2*rootL<Q(1,14400)
assert Q(14,10)*Q(101,100)*Q(2,5)*Q(101,100)**2<1
assert Q(1,10)>0 and (v*(9-3*d)/4).l>D
assert (h*u).h<14*D//10
assert 2*2420**2+2*1200*2*2420<10**8
assert 2*2420**3+3*1200*2*2420**2<10**12
print('Explicit ten-outcome Frobenius radius 10^-60 passed.')

# Conditional outcome contrasts use uncentered weights for each base.
def positive(mat):
    n=len(mat)
    for k in range(n):
        pivot=mat[k][k]
        assert pivot>0,(lab,k,pivot)
        for i in range(k+1,n):
            for j in range(k+1,i+1): mat[i][j]-=mat[i][k]*mat[j][k]//pivot
            mat[i][i]-=n

for lab in range(10):
    unscaled=[[0]*16 for _ in range(16)]
    scaled=[[0]*22 for _ in range(22)]
    for idx,col in enumerate(weight+rotations):
        if lab<9: vals=[col.get(16*lab+j,0) for j in range(16)]
        else:
            vals=[(S if idx<144 and j<4 else 0)-sum(col.get(16*i+j,0) for i in range(9)) for j in range(16)]
        fac=50000 if idx<144 else (7200000 if (idx-144)%16==15 else 0)+144
        for i,x in enumerate(vals):
            for j in range(i+1):
                unscaled[i][j]+=x*vals[j]
                scaled[i][j]+=fac*x*vals[j]
    for i in range(16):
        unscaled[i][i]-=S*S//10**6
        for j in range(i+1): scaled[i][j]=scaled[i][j]*U//(5*S*S)
    positive(unscaled)
    for k,(_,vals,_,diag) in enumerate(tang[7*lab:7*lab+6]):
        for j,x in enumerate(vals): scaled[16+k][j]=fl(x)
        scaled[16+k][16+k]=fl(diag)
    for i in range(22):scaled[i][i]-=6*22
    positive(scaled)
print('All ten independent child-contrast blocks passed rank and quadratic checks.')
# Uniform error and contraction constants with p=min(q)/2.
assert Q(6,S)**2*16*2592*1200**2<Q(2,10**7)**2
assert 30*Q(1,10**80)<Q(1,10**38)**2
assert 1002*(Q(2,10**7)*Q(1001,1000)+(1000+10**10)*Q(1,10**38))<Q(1,1000)
assert 1002*2*10**10*Q(1,10**38)<Q(1,2)
assert 4*(2*2420**2+2*1200*2*2420)<10**10
assert 4*(2*2420**3+3*1200*2*2420**2)<10**14
print('Independent split radius 10^-80 (min(q)/2)^24 passed.')

# Angular smearing at the positive fourth-moment root in dimension three.
s3=(2+(I(3)/2).sqrt())/5
alpha3=(3*s3-1)/2
w2=(I(2)/3).sqrt()
w3=(alpha3+w2+(1+w2)/8)/3
w4=(1+6*w3/(4+2*w3))/4
assert w3.inside('.5036','.5038') and w4.inside('.4008','.401')
print('Angular adaptive simulation: v3 > .5036, v4 > .4008.')

# Global continuous WH phase family, both with and without an orthogonal flag.
sectors={1:[],2:[]}
two_types=[pat for pat in active if len({j%3 for j in pat})==2]
assert len(two_types)==54
for pat in active:
    if pat not in two_types:
        sectors[sum(j//3 for j in pat)%3].append(pat)
assert [len(sectors[k]) for k in (1,2)]==[9,9]
for shrink in (u,I(1)):
    vals=[]
    for pat in sectors[1]:
        if 0 not in pat:continue
        A=list(zip(*(rays[j] for j in pat)))
        G=mm(adj(A),A)
        func=[[zero for _ in pat] for _ in pat]
        for s,t,k,factor in ((d,m,h,shrink),(m,h,d,I(1)),(h,d,m,I(1))):
            mat=mm(shift(G,t*t),shift(G,k*k))
            den=s*(s*s-t*t)*(s*s-k*k)
            func=matadd(func,cmatscale(mat,factor/den))
        Y=mm(A,func)
        vals.append(mul(Y[1][0],conj(Y[2][0])))
    assert len(vals)==3
    re=sum((z[0] for z in vals),I(0))/3
    im=sum((z[1] for z in vals),I(0))/3
    if im.h<0:im=-im
    assert re.h<0 and (im/(-re)).inside('0.2','0.5')
# tan(pi/18) < 1/5 via sin x <= x and cos x >= 1-x²/2.
angle=Q(22,7*18)
assert angle/(1-angle**2/2)<Q(1,5)
cosine=((h+m+d)*(h+m+d)-4)/4
assert cosine.inside('.93','.95')
print('WH phase family covered continuously at both Hesse visibilities.')

# Stronger angular scheme with probability allocated separately to each pair.
def pair_rule(n,w,s,g):
    alpha=(n*s-1)/(n-1)
    k=((n+1)*(n+2)*s*s-4*(n+1)*s+2)/(n*(n-1))
    c=w+(1-w)/(n-1)
    cost=1-2*g+n*g*g
    assert k.l>0
    return (alpha+(n-2)*w+c*(1-k)/(n+1)+c*k*(1-n*g*g))/(n*(1+c*k*cost))
w3=pair_rule(3,w2,I(878)/1000,I(205)/1000)
w4=pair_rule(4,w3,I(91)/100,I(162)/1000)
assert w3.inside('.53196587','.53196588') and w4.inside('.43726518','.43726520')

# Ceiling on the uniform pair-cost formula, for ANY angle and transfer g.
# Subtract target times the positive denominator, then maximize the
# coefficient of k in g exactly. Remaining quadratic in s is negative.
def ceiling(n,w,t):
    c=w+(1-w)/(n-1)
    h=I(n)/(n+1)-n*t+n*t*t/(n*t+1)
    scale=c*h/(n*(n-1))
    A=scale*(n+1)*(n+2)
    B=I(n)/(n-1)-4*(n+1)*scale
    C=-I(1)/(n-1)+(n-2)*w+c/(n+1)-n*t+2*scale
    assert A.h<0 and (4*A*C-B*B).l>0
ceiling(3,w2,I(534)/1000)
ceiling(4,I(534)/1000,I(44)/100)
print('Universal pair rule: v3 > 0.53196587 and v4 > 0.43726518.')
ceiling(4,I(0),I(44)/100)

# The unflagged WH seed has trace one. Drop its last diagonal and the real
# (1,2) entry to leave coordinates on the Hesse score hyperplane.
def pack3(M):
    return [M[0][0][0],M[1][1][0],*M[0][1],*M[0][2],M[1][2][1]]
seeds=[]
for pat in active:
    A=list(zip(*(rays[j] for j in pat)))
    G=mm(adj(A),A)
    inverse=[[zero]*3 for _ in range(3)]
    for x,y,z in ((d,m,h),(m,h,d),(h,d,m)):
        den=x*(x*x-y*y)*(x*x-z*z)
        inverse=matadd(inverse,cmatscale(mm(shift(G,y*y),shift(G,z*z)),I(1)/den))
    cols=mm(A,inverse)
    Y=[[zero]*3 for _ in range(3)]
    for l,j in enumerate(pat):
        x,z=j%3,j//3
        col=[mul(phase[(-z*i)%3],cols[(i+x)%3][l]) for i in range(3)]
        Y=matadd(Y,outer(col,col))
    if pat==(0,1,3):
        vcol=[cols[j][0] for j in range(3)]
        prob=[mul(y,conj(y))[0] for y in vcol]
        zavg=add(add(real(prob[0]),scale(phase[1],prob[1])),scale(phase[2],prob[2]))
        assert mul(zavg,conj(zavg))[0].inside(".14",".16")
    seeds.append([quantize(val/3) for val in pack3(Y)])
sums7=list(map(sum,zip(*seeds)))
gram7=[[72*sum(col[i]*col[j] for col in seeds)-sums7[i]*sums7[j] for j in range(7)] for i in range(7)]
for i in range(7): gram7[i][i]-=72*S*S//10000
positive(gram7)
assert Q(2,S)**2*72*7<Q(1,10**6)**2
assert (Q(1,100000)+2*Q(1,100000)**2)*101<Q(1,72)
print('Qutrit WH local ball: projector Frobenius radius 10^-5.')

# Plane completion and Gram-aware correction. Numerical proposals replaced
# by a univariate rational positivity check using Bernstein coefficients.
from math import comb, prod
def bernstein_positive(coeff,lo,hi,depth=0):
    n=len(coeff)-1
    shifted=[sum(coeff[k]*comb(k,i)*lo**(k-i)*(hi-lo)**i for k in range(i,n+1)) for i in range(n+1)]
    controls=[sum(shifted[k]*Q(comb(i,k),comb(n,k)) for k in range(i+1)) for i in range(n+1)]
    if min(controls)>=0:return
    assert depth<20
    mid=(lo+hi)/2
    bernstein_positive(coeff,lo,mid,depth+1)
    bernstein_positive(coeff,mid,hi,depth+1)
def plane_rule(n,w,B,mu):
    # x=1-t².  mu*x + B*(1-x) >= |a*x+B|*sqrt(1-x).
    a=1-(n-2)*B
    for sign in [-1,1]:
        bernstein_positive([mu,-sign*(a+B),B-mu,sign*a],Q(0),Q(1))
    c=w+(1-w)/(n-1)
    budget=bracket(B*(n-1)+mu,B*(n-1)+mu)
    gain=bracket(1+n*B,1+n*B)
    return (1+(n-2)*w+c*gain)/(n*(1+c*budget))
for n,B in [(3,Q(1583,1000)),(4,Q(61,100))]:
    a=1-(n-2)*B
    # ratio after factoring 1-t is t*(a+B+a*t)/(1+t) (positive f case).
    top=max(Q(k,1000)*(a+B+a*Q(k,1000))/(1+Q(k,1000)) for k in range(1001))
    mu=Q(int(top*10000)+2,10000)
    if n==3:w3plane=plane_rule(n,w2,B,mu)
    else:w4plane=plane_rule(n,w3plane,B,mu)
    print('Plane rule',n,'B =',B,'mu =',mu)
print('Plane-rule enclosures',[(Q(x.l,D).__float__(),Q(x.h,D).__float__()) for x in (w3plane,w4plane)])

# Universal triple SDP ansatz, encoded in the fixed-pair eigenbasis.
from itertools import product as cartesian
params=[Q(k,10000)*Q(9998,10000) for k in [-3718,5550,18865,9787,-7350,-3002]]
ambient=3
def triple_minors(t,r,s,sign,test=None):
    a,b,c,e,f,g=params
    p=[r,(1-r)*s,(1-r)*(1-s)]
    T=[1+t,1-t,0]
    V=[x*x-x for x in T]
    dot=sum(x*y for x,y in zip(T,p))
    h0=Q(1,3)+a*(dot+t*t-Q(3,ambient))+b*(sum(x*y for x,y in zip(V,p))/2-Q(1,ambient**2))
    diag=[]
    off=[]
    for i,(y,l,z) in enumerate(zip(p,T,V)):
        diag.append(h0+(c*(2*y-l)+e*(2*z-2*y*l-(4*t*t-2*dot)/3)
                     +f*(2*t*t*y-dot*l/2-(2*t*t-dot)/3)
                     +g*(l*l*y-((1-t*t)*p[1-i] if i<2 else 0)-2*z*y))/3)
    for i,j in combinations(range(3),2):
        extra=1-t*t if (i,j)==(0,1) else Q(0)
        off.append((2*c-e*(T[i]+T[j])+f*(2*t*t+extra*(1+sign)/2)
                    +g*(T[i]*T[j]-V[i]-V[j]-sign*extra))/3)
    if test is not None:
        ray,y=test
        den=sum(x*x for x in ray)
        nrm=sum(x*x for x in y)
        return (sum(w*w*a for w,a in zip(y,diag))+
                2*sum(y[i]*y[j]*ray[i]*ray[j]*a/den for (i,j),a in zip(combinations(range(3),2),off)))/nrm
    # Entry ij is off_ij times sqrt(p_i p_j) after diagonal rephasing.
    d0,d1,d2=diag
    a01,a02,a12=off
    minor2=d0*d1-a01*a01*p[0]*p[1]
    det=(minor2*d2-d0*a12*a12*p[1]*p[2]-d1*a02*a02*p[0]*p[2]
         +2*a01*a02*a12*p[0]*p[1]*p[2])
    assert all(isinstance(z,Q) for z in [d0,minor2,det])
    return d0,minor2,det,h0-(2*e+f)*(2*t*t-dot)/9

def binverse(n):
    tab=[[Q(comb(n,j))*Q(i,n)**j*(1-Q(i,n))**(n-j) for j in range(n+1)]
         +[Q(i==j) for j in range(n+1)] for i in range(n+1)]
    for i in range(n+1):
        v=tab[i][i]
        tab[i]=[x/v for x in tab[i]]
        for j in range(n+1):
            if j!=i:
                k=tab[j][i]
                tab[j]=[a-k*b for a,b in zip(tab[j],tab[i])]
    return [row[n+1:] for row in tab]

def lines(dims,axis):
    # Lexicographic flattened tensor, last axis fastest.
    stride=prod(dims[axis+1:])
    for block in range(0,prod(dims),stride*dims[axis]):
        for k in range(stride):
            yield [block+k+i*stride for i in range(dims[axis])]
def boxcheck(order,sg):
    deg=(2*order,order,order)
    dims=tuple(k+1 for k in deg)
    net=[triple_minors(*(Q(x,k) for x,k in zip(ix,deg)),sg)[order-1]
         for ix in cartesian(*(range(n) for n in dims))]
    for axis,degree in enumerate(deg):
        inv=binverse(degree)
        for ix in lines(dims,axis):
            vals=[net[i] for i in ix]
            for i,row in zip(ix,inv):net[i]=sum(x*y for x,y in zip(row,vals))
    net=[int(x*10**45//1) for x in net]
    paths=[list(lines(dims,j)) for j in range(3)]
    count=0
    stack=[(net,0)]
    while stack:
        block,depth=stack.pop()
        if min(block)>0:
            count+=1
            continue
        assert depth<60 and max(block)>0
        a,b=[0]*len(net),[0]*len(net)
        for ix in paths[depth%3]:
            vals=[block[i] for i in ix]
            for i,j in zip(ix,reversed(ix)):
                a[i],b[j]=vals[0],vals[-1]
                vals=[(v+w)//2 for v,w in zip(vals,vals[1:])]
        stack.extend([(a,depth+1),(b,depth+1)])
    return count
leafcounts=[[boxcheck(order,sg) for order in [1,2,3]] for sg in [-1,1]]
v3triple=(2*params[2]/3-4*params[3]/9+2*params[4]/9)
v4triple=plane_rule(4,bracket(v3triple,v3triple),Q(61,100),Q(39,400))
print('Triple SDP:',v3triple,'Bernstein leaves',leafcounts)
print('Dimension four',Q(v4triple.l,D).__float__())

ambient=4
params=[Q(k,10000)*Q(9998,10000) for k in [-3144,4741,15779,8186,-6241,-2562]]
counts4=[[boxcheck(order,sg) for order in (1,2,3)] for sg in [-1,1]]
# Scalar on the extra dimension is affine in p. Three simplex vertices
# suffice; its value there is quadratic in the pair overlap amplitude.
for r,s in [(Q(1),Q(0)),(Q(0),Q(1)),(Q(0),Q(0))]:
    f0,fm,f1=[triple_minors(t,r,s,1)[3] for t in [Q(0),Q(1,2),Q(1)]]
    c2=2*(f0-2*fm+f1)
    bernstein_positive([f0-Q(1,10**9),f1-f0-c2,c2],Q(0),Q(1))
recovery=Q(1,3)-3*params[0]/4-params[1]/16
assert recovery>0
assert triple_minors(Q(1),Q(0),Q(0),1)[3]>0
v4direct=params[2]/2-params[3]/4+params[4]/8+3*recovery/32
assert v3triple>Q(65,100) and v4direct>Q(50,100)
print('Direct four-dimensional extension:',v4direct,'Bernstein leaves',counts4)

# Critical WH fiducials h_0 and h_(+/-2pi/9): orthonormal Hermitian coordinates.
cos9=threshold['roots']([8,0,-6,1],[('.76','.77')])[0] # cos(2pi/9), since cos(6pi/9)=-1/2
cc9=bracket(*cos9); sin9=(1-cc9*cc9).sqrt()
def packHS(M):
    return [M[i][i][0] for i in range(3)]+[iv(2).sqrt()*v for i,j in combinations(range(3),2) for v in M[i][j]]
def gdet(A):
    val=zero
    for perm in permutations(range(3)):
        sign=(-1)**sum(perm[i]>perm[j] for i,j in combinations(range(3),2))
        val=add(val,scale(mul(mul(A[0][perm[0]],A[1][perm[1]]),A[2][perm[2]]),sign))
    return val
from itertools import permutations
def local_certificate(theta):
    rr=[]
    for z,x in cartesian(range(3),repeat=2):
        ray=[zero,real(I(1)/iv(2).sqrt()),scale(theta,-I(1)/iv(2).sqrt())]
        rr.append([mul(phase[z*((i-x)%3)%3],ray[(i-x)%3]) for i in range(3)])
    allcols=[[],[]]
    for i,j in combinations(range(1,9),2):
        labels=[0,i,j]
        raymat=list(zip(*(rr[k] for k in labels)))
        # By diagonal-unitary equivalence and row-dependent Z relabeling
        # the only possible determinants are 0 and 3/8 (Gram determinant).
        det=gdet(raymat)
        if mul(det,conj(det))[0].h<D//8:continue
        assert mul(det,conj(det))[0].l>D//4
        G=mm(adj(raymat),raymat)
        for group,shrink in enumerate((I(1),u)):
            inv=[[zero]*3 for _ in labels]
            for s,t,k,factor in ((d,m,h,shrink),(m,h,d,I(1)),(h,d,m,I(1))):
                inv=matadd(inv,cmatscale(mm(shift(G,t*t),shift(G,k*k)),factor/(s*(s*s-t*t)*(s*s-k*k))))
            C=mm(raymat,inv)
            acc=[[zero]*3 for _ in labels]
            for off,label in enumerate(labels):
                x,z=label%3,label//3
                ray=[mul(phase[-z*k%3],C[(k+x)%3][off]) for k in range(3)]
                acc=matadd(acc,outer(ray,ray))
            allcols[group].append([quantize(v) for v in packHS(cmatscale(acc,I(1)/3))])
    for cols in allcols:
        assert len(cols)==24
        ss=list(map(sum,zip(*cols)))
        mat=[[24*sum(q[i]*q[j] for q in cols)-ss[i]*ss[j] for j in range(9)] for i in range(9)]
        for normal in [packHS(outer(rr[0],rr[0])),[I(1)]*3+[I(0)]*6]:
            vn=list(map(quantize,normal))
            for i in range(9):
                for j in range(i+1):mat[i][j]+=24*vn[i]*vn[j]
        # All rows of the true minimum-norm right inverse have norm <4.1.
        # Invert the quantized normal-augmented Gram over the rationals.
        aug=[[Q(mat[max(i,j)][min(i,j)],24*S*S) for j in range(9)]+[Q(i==j) for j in range(9)] for i in range(9)]
        for i in range(9):
            pivot=aug[i][i]
            assert pivot>0
            aug[i]=[x/pivot for x in aug[i]]
            for j in range(9):
                if j!=i:
                    f=aug[j][i];aug[j]=[x-f*y for x,y in zip(aug[j],aug[i])]
        for col in cols:
            rhs=[Q(24*x-y,24*S) for x,y in zip(col,ss)]
            sol=[sum(x*y for x,y in zip(row[9:],rhs)) for row in aug]
            assert sum(x*x for x in sol)<16
        # Column error < 2/S per coordinate before centering. Gram error
        # <= (2||A||+||err||)||err|| with ||A||_F<12 by seed/normal norms.
        assert Q(2,S)**2*26*9<Q(1,10**10)**2
        assert (Q(2,10**10)+4*25*Q(1,10**10))/Q(69,1000)**2<Q(1,1000)
        for i in range(9):mat[i][i]-=24*S*S*49//10000
        positive(mat)
    return rr
local_certificate(real(1))
local_certificate((cc9,sin9))
assert Q(2,S)**2*26*9<Q(1,10**6)**2
assert (Q(25,10000)+2*Q(25,10000)**2)<Q(69,1000)/24
print('Both critical WH orbits: local tangent right-inverse tests passed.')

assert (Q(8,10)*Q(12,1000)+2*Q(12,1000)**2)/(1-Q(12,1000)**2)*Q(41,10)<Q(1,24)

upper_tests={3: [[20, [0, 882, 471], 1, [0, 4711, -8821]], [3, [0, 1000, 0], 1, [10000, 0, 0]], [20, [816, 509, 272], -1, [9024, -3800, -2031]], [12, [0, 0, 1000], 1, [10000, 0, 0]], [9, [707, 0, 707], 1, [9306, 0, -3662]], [8, [667, 0, 745], -1, [9393, 0, -3432]]], 4: [[0, [408, 373, 833], 1, [6858, 6698, -2846]], [20, [0, 471, 882], -1, [0, -8821, 4711]], [3, [0, 1000, 0], -1, [10000, 0, 0]], [11, [667, 0, 745], 1, [-9467, 0, 3221]], [10, [667, 0, 745], 1, [-9462, 0, 3237]], [4, [0, 1000, 0], -1, [10000, 0, 0]]]}
def dual_cap(n,tests):
    global params,ambient
    old=params,ambient
    ambient=n
    cols=[]
    for tt,ray,sg,y in tests:
        norm=sum(a*a for a in ray)
        r=Q(ray[0]**2,norm)
        s=Q(ray[1]**2,norm-ray[0]**2) if r<1 else Q(0)
        vals=[]
        for j in range(6):
            params=[Q(i==j) for i in range(6)]
            vals.append(triple_minors(Q(tt,20),r,s,sg,(ray,y))-Q(1,3))
        cols.append(vals)
    obj=([0,0,Q(2,3),Q(-4,9),Q(2,9),0] if n==3 else
         [Q(-9,128),Q(-3,512),Q(1,2),Q(-1,4),Q(1,8),0])
    aug=[list(row)+[-Q(c)] for row,c in zip(zip(*cols),obj)]
    for j in range(6):
        k=next(k for k in range(j,6) if aug[k][j])
        aug[k],aug[j]=aug[j],aug[k]
        u=aug[j][j];aug[j]=[a/u for a in aug[j]]
        for k in range(6):
            if k!=j:
                u=aug[k][j];aug[k]=[a-u*b for a,b in zip(aug[k],aug[j])]
    masses=[row[-1] for row in aug]
    assert min(masses)>0
    params,ambient=old
    return sum(masses)/3+(Q(1,32) if n==4 else 0)
assert dual_cap(3,upper_tests[3])<Q(666,1000)
assert dual_cap(4,upper_tests[4])<Q(558,1000)

# Large dominant outcome. All quantities in these inequalities are
# pre-channel per-outcome operator budgets from the aligned flag simulation.
def dominant(n,w,target):
    cap=(n-1)*w/(n-w)
    lam=iv(1)*bracket(target,target)/cap
    eps=Q(1,10**8);s=Q(1,100000)
    ell=I(lam.l,lam.h)
    assert ell.h<D
    # Scalar white noise for good labels dominates the off-line blocks.
    tilt=bracket(s,s).sqrt()+bracket(s,s)
    assert ((1-ell)/n-target.numerator*tilt/target.denominator).l>0
    # Sum of individual binary residual operator costs, leaving the flag.
    trace_good=bracket(n-1+eps,n-1+eps)
    spent=trace_good*((1-ell)/n+target.numerator*tilt/target.denominator)+bracket(eps/s+eps/n,eps/s+eps/n)
    assert (1-ell-spent).l>0
dominant(3,w2,Q(7,10))
dominant(4,bracket(v3triple,v3triple),Q(575,1000))
for n,par in [(3,[-3718,5550]),(4,[-3144,4741])]:
    a,b=[Q(x,10000)*Q(9998,10000) for x in par]
    hsame=Q(1,3)+a*(3-Q(3,n))+b*(1-Q(1,n*n))
    assert hsame>Q(1,20)
    # If m <= (N-1/(2N))/(N²-1), every nonzero weight is >=1/(2N).
    assert n-(n*n-1)*(Q(n)-Q(1,2*n))/(n*n-1)==Q(1,2*n)
print('Six-test ansatz caps, balanced and dominant regimes passed.')

# Feed the improved qutrit threshold into the angular pair/plane rule.
sang=Q(885,1000); w=v3triple; Bp=Q(603,1000); mp=Q(1042,10000)
ap=1-2*Bp
for sign in (-1,1):
    bernstein_positive([mp,-sign*(ap+Bp),Bp-mp,sign*ap],Q(0),Q(1))
ka=(30*sang**2-20*sang+2)/12
ca=w+(1-w)/3
v4angle=((4*sang-1)/3+2*w+ca*(1-ka)/5+ca*ka*(1+4*Bp))/(4*(1+ca*ka*(3*Bp+mp)))
assert v4angle>Q(501,1000)
print('Independent angular four-dimensional bound > 0.501.')

# Exhaustive chart cover. The zipapp carries its own immutable integer data.
import json, zipfile, sys
from functools import lru_cache
def zi_mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def zi_conj(a):return a[0],-a[1]
def zi_dot(a,b):
    z=[zi_mul(x,y) for x,y in zip(a,b)]
    return sum(v[0] for v in z),sum(v[1] for v in z)
Pprec=10**10
Uprec=10**15
Vprec=10**11
# The intervals are much narrower than one unit at this precision.
def approx(x,N):
    k=x.l*N//D
    assert x.h*N-k*D<2*D
    return k
omegas=[(Uprec,0),(-Uprec//2,approx(rt3/2,Uprec)),(-Uprec//2,-approx(rt3/2,Uprec))]
pair3=[(0,1),(0,2),(1,2)]
def validate_basis(row):
    labels,L,R=row
    assert len(labels)==3 and len(set(labels))==3 and all(0<=j<9 for j in labels)
    def decode(mat):
        B=[[(mat[2*(3*i+j)],mat[2*(3*i+j)+1]) for j in range(3)] for i in range(3)]
        gram_err=0
        for i in range(3):
            for j in range(3):
                re,im=zi_dot(B[i],map(zi_conj,B[j]))
                gram_err+=(re-int(i==j)*Pprec**2)**2+im**2
        assert gram_err*10**18<Pprec**4
        return B
    L,R=decode(L),decode(R)
    out=[]
    for sh in (Uprec,approx(u,Uprec)):
        cols=[]
        for j,lab in enumerate(labels):
            x,z=lab%3,lab//3
            vcol=[]
            for k in range(3):
                v0=zi_dot(L[(k+x)%3],[(R[l][j][0]*f,R[l][j][1]*f) for l,f in enumerate((Uprec,Uprec,sh))])
                vcol.append(zi_mul(omegas[-z*k%3],v0))
            cols.append(vcol)
        denom=Pprec**4*Uprec**4
        def entry(i,j,part):
            n=sum(zi_mul(v[i],zi_conj(v[j]))[part] for v in cols)*3
            if i==j:n+=(Uprec**2-sh**2)*(denom//Uprec**2)
            return n*Vprec//(9*denom)
        out.append([entry(i,i,0) for i in range(3)]+[entry(i,j,k) for i,j in pair3 for k in (0,1)])
    return out
def chart_control(pos,side,G):
    a,b,c,d0=pos
    y=[(2*a,2*b),(G+c,d0),(-G+c,d0)]
    def entry(i,j,part):
        val=2*zi_mul(y[i],zi_conj(y[j]))[part]
        if part==0:val-=side**2*(4*int(i==j==0)+int(i>0 and j>0))
        return val
    return [entry(i,i,0) for i in range(3)]+[entry(i,j,k) for i,j in pair3 for k in (0,1)]
def verify_node(data,bases,G):
    pos=data[:4];side=data[4]
    A=chart_control(pos,side,G);trA=sum(A[:3])
    assert trA>0
    for mode,(rad,ids,masses) in enumerate(data[5:]):
        assert len(ids)==len(masses) and all(k>=0 for k in ids) and all(w>0 for w in masses)
        tot=sum(masses); target=(1+4*cosine)/6 if mode==0 else v
        # m encoded with denominator 10^10.
        excess=rad*D-10**10*target.h
        assert excess>0
        err=0
        for j in range(9):
            z=sum(w*bases[k][mode][j] for k,w in zip(ids,masses))
            want=(10**10-rad)*trA*int(j<3)+3*rad*A[j]
            e=abs(z*3*trA*10**10-want*tot*Vprec)
            err+=(1 if j<3 else 2)*e
        den=tot*Vprec*3*trA*10**10
        # Frobenius distance < (m-t)/(10t) even after polar correction.
        assert (err*10**9+5*den)*100*10**9*target.h < excess*den*10**9
    return tuple(data[:5])

def geometry(G):
    mags=10**8
    ray0=[real(0),real(1),real(-1)]
    dirs=[[real(2),zero,zero],[(I(0),I(2)),zero,zero],[zero,real(1),real(1)],[zero,(I(0),I(1)),(I(0),I(1))]]
    rr=[[(scale(phase[(z*(i-x))%3],[0,1,-1][(i-x)%3])) for i in range(3)] for z,x in cartesian(range(3),repeat=2)]
    def inner(r,w):return mm([list(map(conj,r))],[[q] for q in w])[0][0]
    base=[inner(r,ray0) for r in rr]
    slopes=[[inner(r,w) for w in dirs] for r in rr]
    grad=[[2*mul(conj(b),t)[0] for t in row] for b,row in zip(base,slopes)]
    cfs=[0,3,1,-2,7,-4,5,-3,8]
    lines=[]
    for a,b,c,f in cartesian(range(3),repeat=4):
        if (a*f-b*c)%3:
            perm=[(a*x+b*z)%3+3*((c*x+f*z)%3) for z,x in cartesian(range(3),repeat=2)]
            lines.append([approx(sum((t*(grad[i][k]-grad[perm[i]][k]) for i,t in enumerate(cfs)),I(0)),mags) for k in range(4)])
    slopes=[[[approx(v,mags) for v in q] for q in row] for row in slopes]
    base=[[approx(v,mags) for v in q] for q in base]
    def excluded(pos,side):
        ctr=[2*x+side for x in pos]
        lower=[max(0,abs(x)-side) for x in ctr]
        if sum(w*x*x for w,x in zip([2,2,1,1],lower))>4*G*G:return True
        if any(sum(a*x+abs(a)*side for a,x in zip(row,ctr))+24*G<0 for row in lines):return True
        for b,row in zip(base,slopes):
            lo=[max(0,abs(2*G*b[j]+sum(q[j]*x for q,x in zip(row,ctr)))-sum(abs(q[j])*side for q in row)-30*G) for j in (0,1)]
            if sum(x*x for x in lo)>(4*G*mags)**2:return True
        return False
    return excluded

@lru_cache(None)
def local_chart(root,path):
    theta=[real(1),(cc9,sin9),(cc9,-sin9)][root]
    y=[zero,real(1),scale(theta,-1)]
    for op in path:
        if op==0:y=y[-1:]+y[:-1]
        elif op==1:y=[mul(x,w) for x,w in zip(y,phase)]
        elif op==2:y=[r[0] for r in mm([[scale(phase[i*j%3],I(1)/rt3) for j in range(3)] for i in range(3)],[[a] for a in y])]
        elif op==3:y=[y[0],y[1],mul(phase[1],y[2])]
        else:raise ValueError(op)
    den=sub(y[1],y[2]);q=mul(den,conj(den))[0]
    return [c for z in [y[0],add(y[1],y[2])] for c in scale(mul(z,conj(den)),I(1)/q)]

def check_complete_cover(blob):
    G,rawbases,nodes,local=blob
    assert G>=1 and G&(G-1)==0
    bases=[validate_basis(b) for b in rawbases]
    good={verify_node(n,bases,G) for n in nodes}
    critical={tuple(q[:5]):(q[5],tuple(q[6])) for q in local}
    excluded=geometry(G)
    counts=[0,0,0]
    def visit(pos,side):
        if excluded(pos,side):counts[0]+=1;return
        key=(*pos,side)
        if key in critical:
            chi=local_chart(*critical[key])
            delta=[(iv(2*x+side)/(2*G))-c for x,c in zip(pos,chi)]
            radius=sum((z*z for z in delta),I(0))
            assert 2*(I(max(0,radius.l),radius.h).sqrt()+I(side)/G).h<12*D//1000
            counts[1]+=1;return
        if all(tuple(x+side*b for x,b in zip(pos,bits))+(side,) in good for bits in cartesian((0,1),repeat=4)):
            counts[2]+=1;return
        assert side%2==0,('uncovered chart cell',pos,side)
        for bits in cartesian((0,1),repeat=4):visit(tuple(x+side//2*b for x,b in zip(pos,bits)),side//2)
    visit((-G,)*4,2*G)
    print('Certified full WH chart (excluded, local, interpolated):',counts)

from pathlib import Path
app=Path(sys.argv[0])
if not zipfile.is_zipfile(app):
    app=app.with_name("verify_global.pyz")
with zipfile.ZipFile(app) as archive:
    check_complete_cover(json.loads(archive.read("cover.json")))
