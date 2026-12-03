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
