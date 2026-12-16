# Verifies the generating-function reduction used in notes.md for Merca 2009.06612 Conj 1-3.
# Brute force over lambda_1>=...>=lambda_n>=0 (sum n) vs. coefficient formulas from A1=1-sqrt(1-2x), A2=(1-2x)^{-1/2}-1.
from fractions import Fraction as F
from math import comb, factorial
import sys
NB=int(sys.argv[1]) if len(sys.argv)>1 else 22     # brute force range
NG=int(sys.argv[2]) if len(sys.argv)>2 else 400    # GF-formula range for the inequalities
def parts(n,m=None):
    if m is None: m=n
    if n==0: yield (); return
    for k in range(min(n,m),0,-1):
        for r in parts(n-k,k): yield (k,)+r
def dfact(m):
    r=1
    while m>1: r*=m; m-=2
    return r
M=max(NB,NG)+2
b=[F(comb(2*m,m),2**m) for m in range(M)]          # [x^m](1-2x)^{-1/2}
# n c_n = [x^{n-1}] (2(1-2x)^{-1/2}+1)/(3+2x) ;  f_n = [x^{n-1}] (2(1-2x)^{-1/2}+(1-2x)^{-1})/(3-8x)
def ncn(n):
    N=n-1; return sum(F((-2)**k,3**(k+1))*(2*b[N-k]+(1 if N-k==0 else 0)) for k in range(N+1))
def fn(n):
    N=n-1; return sum(F(8**k,3**(k+1))*(2*b[N-k]+2**(N-k)) for k in range(N+1))
ok=True
for n in range(1,NB+1):
    S={}
    for key in ['o1','e1','o3','e3','c2a','c2b','c3a','c3b']: S[key]=F(0)
    for lam in parts(n):
        l=list(lam)+[0]*(n-len(lam)); B=1
        for i in range(n): B*=comb(l[i],l[i+1] if i+1<n else 0)
        den=1;c1=1;c2=1
        for i in range(n): den*=(i+1)**l[i]; c1*=abs(2*i-1)**l[i]; c2*=(2*i+1)**l[i]
        W1=F(c1,den);W2=F(c2,den);k=l[0];s=(-1)**(1+k)
        if k%2: S['o1']+=B*F(n,k)*W1; S['o3']+=B*F(n,k)*W2
        else:   S['e1']+=B*F(n,k)*W1; S['e3']+=B*F(n,k)*W2
        S['c2a']+=B*F(k,n+1)*W1; S['c2b']+=s*B*F(k,n+1)*W2
        S['c3a']+=(1+k)*B*W1; S['c3b']+=s*(1+k)*B*W2
    # predicted values
    pr={'o1':2**(n-2)+ncn(n)/2 if n>1 else 1,'e1':2**(n-2)-ncn(n)/2 if n>1 else 0,
        'o3':F(2**n,4)+fn(n)/2,'e3':-F(2**n,4)+fn(n)/2,
        'c2a':F(2**n*factorial(n)-dfact(2*n-1),factorial(n+1)),
        'c2b':(F(1,2) if n==1 else -F(dfact(2*n-3),factorial(n+1))),
        'c3a':2**n,'c3b':(2 if n==1 else 0)}
    good=all(S[x]==pr[x] for x in S); ok&=good
    if not good: print('MISMATCH',n,{x:(S[x],pr[x]) for x in S if S[x]!=pr[x]})
print('brute force vs GF formulas n<=%d:'%NB,'OK' if ok else 'FAIL')
print('n=2 values: c_2*2=',ncn(2),' f_2=',fn(2),'(need >0 and >6)')
bad=[n for n in range(3,NG+1) if not (ncn(n)>0 and fn(n)>3*2**(n-1))]
print('Conj1 conditions n c_n>0 and f_n>3*2^(n-1) for 3<=n<=%d: failures'%NG,bad)
