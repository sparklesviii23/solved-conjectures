# Replay: python3 -I liu.py a b c
# Liu (arXiv:2409.19907, Theorem 2.2) bounds K and N^k for gamma^k_{a,b,c,3/2,1/2}, plus the finite check.
from fractions import Fraction as Fr
import math, sys
a,b,c=map(int,sys.argv[1:4]); A=Fr(3,2); B=Fr(1,2); s=a+b+c; abc=a*b*c
P=abc; M=4*P+10
al=[0]*(M+1); al[0]=1
for e in (a,b,c):
    for n in range(e,M+1): al[n]+=al[n-e]
D=max(abs(Fr(al[n])-Fr(n*n+s*n,2*abc)) for n in range(M+1))
def R(u,v,w):
    u,v,w=Fr(u),Fr(v),Fr(w); disc=v*v-4*u*w
    if disc<0: return 1.0
    return max(1.0,(-float(v)+math.sqrt(float(disc)))/(2*float(u)))
AB=A-B
H=[(2*AB**2/abc, AB*(2*A-2*B+s)/abc, AB*(A-B+s)/(2*abc)-2*D),
   (2*AB*(A+B)/abc, AB*(2*A+4*B+s)/abc, AB*(A+3*B+s)/(2*abc)-3*D),
   (4*A*AB/abc, 2*(2*A+B)*AB/abc, -AB*(A-3*B+s)/abc-3*D),
   (4*A*AB/abc, 2*AB*(2*A-B)/abc, -AB*(A+5*B+s)/abc-4*D),
   (4*A*AB/abc, 2*AB*(2*A-B)/abc, -(24*AB*(A+B)+s*s)/(8*abc)-5*D),
   (4*A*AB/abc, 6*AB*(2*A-B)/abc, AB*(A-11*B+s)/abc-4*D),
   (2*AB*(3*A-B)/abc, AB*(10*A-8*B+s)/abc, 3*AB*(A-5*B+s)/(2*abc)-6*D),
   (4*A*AB/abc, 6*AB*(2*A+B)/abc, AB*(A+13*B+s)/abc-4*D),
   (2*AB*(3*A+B)/abc, AB*(10*A+s+10*B)/abc, 3*AB*(A+7*B+s)/(2*abc)-7*D),
   (4*A*AB/abc, 2*AB*(8*A+B)/abc, AB*(A-15*B+s)/abc-4*D),
   (8*A*AB/abc, 4*AB*(4*A+B)/abc, -2*AB*(A-7*B+s)/abc-7*D),
   (4*A*AB/abc, 2*AB*(8*A-B)/abc, -AB*(A+17*B+s)/abc-4*D),
   (8*A*AB/abc, 4*AB*(4*A-B)/abc, -2*AB*(A+9*B+s)/abc-8*D)]
K=math.ceil(max(R(*h) for h in H))
def Lk(k):
    G=[(2*AB*(2*A*k-A-B)/abc, (2*k+1)*AB*(2*A*k-A-B)/abc, -Fr(s*s,8*abc)-D),     # -(4l+1)D: l-part folded below
       ]
    # include the -(4l+r)D terms: linear coefficient gets -4D, constant gets -rD
    G=[(2*AB*(2*A*k-A-B)/abc, (2*k+1)*AB*(2*A*k-A-B)/abc-4*D, -Fr(s*s,8*abc)-1*D),
       (4*AB*(A*k-B)/abc, AB*(4*A*k*k+4*A*k-6*B*k+A-3*B+s)/abc-4*D, (2*k+1)*AB*(2*A*k-2*B*k+A-B+s)/(2*abc)-2*D),
       (4*AB*(A*k+B)/abc, AB*(4*A*k*k+4*A*k+6*B*k+A+5*B+s)/abc-4*D, (2*k+1)*AB*(2*A*k+2*B*k+A+3*B+s)/(2*abc)-3*D),
       (4*AB*(A*k+B)/abc, AB*(4*A*k*k+8*A*k+2*B*k-A+7*B-s)/abc-4*D, AB*(4*A*k*k+4*A*k+2*B*k-A+3*B-s)/abc-3*D),
       (4*AB*(A*k-B)/abc, AB*(4*A*k*k+8*A*k-2*B*k-A-9*B-s)/abc-4*D, AB*(4*A*k*k+4*A*k-2*B*k-A-5*B-s)/abc-4*D)]
    return math.ceil(max(R(*g) for g in G))
Ns=[]
for k in range(1,K):
    L=Lk(k); m=k+2*L; Ns.append(int(A*m*m+B*m))
print(f'triple {(a,b,c)}: D = {D}, K = {K}, N^k (k=1..K-1) = {Ns}')
if len(sys.argv)>4:
    # finite check: gamma^k(n) >= 0 for n < N^k, 1 <= k < K
    bad=0
    for k,N in zip(range(1,K),Ns):
        g=[0]*(N+1)
        j=-k-1
        while True:     # j < -k
            e=int(A*j*j+B*j)
            if e>N: break
            g[e]+=(-1)**((j+k)%2); j-=1
        j=k
        while True:
            e=int(A*j*j+B*j)
            if e>N: break
            g[e]+=(-1)**((j+k)%2); j+=1
        for f in (a,b,c):
            for n in range(f,N+1): g[n]+=g[n-f]
        negs=[n for n in range(N+1) if g[n]<0]
        if negs: bad+=1; print(f'  k={k}: negative coefficients at n = {negs[:10]} (total {len(negs)})')
        else: print(f'  k={k}: gamma^k(n) >= 0 for all n < {N}')
    print('FINITE CHECK', 'PASSED' if bad==0 else 'FAILED')
