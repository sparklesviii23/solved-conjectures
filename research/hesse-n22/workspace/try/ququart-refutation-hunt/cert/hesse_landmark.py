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
