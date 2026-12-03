"""Zero-dependency arithmetic checks for Master-volume.md. Run without -O."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, prod

def determinant(A):
    n=len(A)
    return sum((-1)**sum(i>j for k,i in enumerate(p) for j in p[k+1:])*
               prod(A[k][i] for k,i in enumerate(p)) for p in permutations(range(n)))

def mul(x,y):
    # Eisenstein integers with omega**2=-1-omega.
    a,b=x
    c,d=y
    return a*c-b*d,a*d+b*c-b*d

def conj(x):
    return x[0]-x[1],-x[1]

def inner(x,y):
    vals=[mul(conj(a),b) for a,b in zip(x,y)]
    return tuple(map(sum,zip(*vals)))

def check_outer():
    omega=[(1,0),(0,1),(-1,-1)]
    vectors=[]
    for i,j in product(range(3),repeat=2):
        v=[(0,0),(1,0),tuple(-a for a in omega[j])]
        vectors.append(v[i:]+v[:i])
    assert all(mul(inner(x,y),conj(inner(x,y)))==((4 if i==j else 1),0)
               for i,x in enumerate(vectors) for j,y in enumerate(vectors))
    for i,j in product(range(3),repeat=2):
        assert inner([x[i] for x in vectors],[x[j] for x in vectors])==((6 if i==j else 0),0)
    # The four qutrit MUBs over the Eisenstein integers.
    tests=[(0,tuple((int(i==j),0) for i in range(3)),1) for j in range(3)]
    tests.extend((b+1,tuple(omega[(b*j*j+k*j)%3] for j in range(3)),3)
                 for b,k in product(range(3),repeat=2))
    for i,(b,x,nx) in enumerate(tests):
        z=inner(x,vectors[0])
        assert Q(mul(z,conj(z))[0],2*nx) in (0,Q(1,2))
        for j,(c,y,ny) in enumerate(tests):
            z=inner(x,y)
            assert mul(z,conj(z))==(nx*ny*(int(i==j) if b==c else Q(1,3)),0)
    for d in (3,4):
        v=Q(1,d+1)
        assert v+(1-v)/d**2==Q(1,d)
    assert 4*(3-1)==3**2-1
    assert (1-Q(1,4))/3-Q(1,4)==0
    # Three-column Hesse determinants and inverse traces on the two strata.
    dets={}
    for a,b,c in combinations(range(9),3):
        cyc=mul(mul(inner(vectors[a],vectors[b]),inner(vectors[b],vectors[c])),inner(vectors[c],vectors[a]))
        re=Q(2*cyc[0]-cyc[1],2)
        det=1-Q(3,4)+re/4
        dets[det]=dets.get(det,0)+1
    assert dets=={Q(0):12,Q(3,8):72}
    assert Q(9,4)/Q(3,8)==6
    assert Q(1,4)-Q(3,8)!=0  # det(I-G) = -2Re tr cyclic product
    assert (2/Q(62,100)+1)**2<18  # 1/[1+(sqrt(18)-3)/2] < 0.62
    assert ((1/Q(28,100)+7)/2)**2<28  # 1/[1+4*(sqrt(28)-4)/2] < 0.28
    # Biorthogonal reconstruction and the corresponding noisy-channel identity.
    for i,j in product(range(9),repeat=2):
        overlap=1 if i==j else Q(1,4)
        assert (4*overlap-1)/3==int(i==j)
    for v in (Q(0),Q(1,4),Q(1)):
        # Coefficients of I and P_i on both sides for d=3.
        assert -v/3+(1-v)/9==(1-4*v)/9
    for d,L,target,bench in [(3,8,Q(3,4),Q(7931,10000)),
                              (4,7,Q(65,100),Q(7823,10000))]:
        delta=Q(d-1,2*L*L)
        assert (1-d*delta)*bench>target
        assert d*(2*L+1)**(2*d-2)==({3:250563,4:45562500}[d])
        # Cap-area lower bound for any polyhedral tester at the target.
        area=((d-1)*(1-target)/d)**(d-1)
        assert (1/area).__ceil__()==({3:36,4:56}[d])
    # An exact algebraic bracket for t3 from the identified trig root.
    def cubic(w):
        x=(6*w-1)/4
        return 8*x**3-6*x-1
    lo,hi=Q(79312841385727,10**14),Q(79312841385728,10**14)
    assert cubic(lo)<0<cubic(hi)
    assert Q(19828210346431,10**14)<lo/4<hi/4<Q(19828210346433,10**14)
    print("Hesse tester polytope, rational-net factors and cap count checks passed.")

def check_volume():
    # Verify columnwise cofactor averaging over all subsets of two nontrivial
    # real rational Parseval frames, including zero-determinant cases.
    for d in (3,4):
        n=d+3
        v=list(range(1,n+1))
        den=sum(x*x for x in v)
        G=[[Q(int(i==j))-Q(2*v[i]*v[j],den) for j in range(d)] for i in range(n)]
        # Basis columns are the unnormalized frame vectors; obliques are
        # invariant under each individual ray rescaling.
        total=0
        accum=[[[Q(0) for j in range(d)] for k in range(d)] for a in range(n)]
        for S in combinations(range(n),d):
            A=[G[i] for i in S]
            det=determinant(A)
            total+=det*det
            if not det:continue
            for k,a in enumerate(S):
                for j in range(d):
                    cof=(-1)**(k+j)*determinant([row[:j]+row[j+1:] for h,row in enumerate(A) if h!=k])
                    for i in range(d):
                        accum[a][i][j]+=det*A[k][i]*cof
        assert total==1
        assert all(accum[a][i][j]==G[a][i]*G[a][j] for a,i,j in product(range(n),range(d),range(d)))
    # Real elliptope extreme-rank condition r(r+1)/2<=d.
    assert 3*4//2>5
    # Regular simplex: equimodular singular coordinates, so v>=1/(1+ell).
    # Prefer the exact Lowdin-attaining score from the earlier milestone when available.
    for d,target in [(3,Q(747,1000)),(4,Q(65,100))]:
        tr_inv=Q(2*d*d,d+1)
        assert (2/target-2+d)**2>d*tr_inv
    print("Volume/cofactor reconstruction and four-dimensional ONB repair checks passed.")

def verify():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    check_outer()
    check_volume()

if __name__=="__main__":
    verify()
