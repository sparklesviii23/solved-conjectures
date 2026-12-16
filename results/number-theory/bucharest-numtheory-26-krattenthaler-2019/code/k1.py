# Conj 41 (KMR 1912.04658), k=1 case.  GF of the Conj-41 sum is S_k(q)/(q,q^4;q^5)_inf where
# S_k = (-1)^{k-1}(T_k/(q;q)_inf - 1)(q,q^6,q^7;q^7)_inf (Conj 40 series), T_k = sum_{j=-(k-1)}^{k} (-1)^j q^{j(3j-1)/2}.
# Also directly: sum_j (-1)^j A(n - j(3j-1)/2) - delta(n), with A from (11.1) and delta from theta = (q;q)*sum A q^n.
import sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 3000
def mul_prod_inv(a,parts):  # a / prod (1-q^m)
    a=a[:]
    for m in parts:
        for i in range(m,N+1): a[i]+=a[i-m]
    return a
def mul_prod(a,parts):
    a=a[:]
    for m in parts:
        for i in range(N,m-1,-1): a[i]-=a[i-m]
    return a
one=[1]+[0]*N
Apar=[m for m in range(1,N+1) if m%5 in (1,4)]+[m for m in range(1,N+1) if m%7 in (2,3,4,5)]
A=mul_prod_inv(one,Apar)
theta=mul_prod(A,range(1,N+1))   # (q;q)*sum A q^n = sum (-1)^{t(n)} q^{a_n}
k=1
T=[0]*(N+1)
for j in range(-(k-1),k+1):
    e=j*(3*j-1)//2
    if e<=N: T[e]+=(1 if j%2==0 else -1)
c=[0]*(N+1)
for i,t in enumerate(T):
    if t:
        for n in range(i,N+1): c[n]+=t*A[n-i]
c=[(-1)**(k-1)*(c[n]-theta[n]) for n in range(N+1)]
# Conj 40 series for k=1
P=mul_prod_inv(T,range(1,N+1)); P[0]-=1
S=mul_prod(P,[m for m in range(1,N+1) if m%7 in (0,1,6)])
S=[(-1)**(k-1)*x for x in S]
print('A[0..12]',A[:13]); print('theta nonzero first',[(i,x) for i,x in enumerate(theta[:40]) if x])
print('Conj41 k=1 first 15',c[:15])
neg=[n for n in range(N+1) if c[n]<0]; zero=[n for n in range(2,N+1) if c[n]==0]
print('Conj41 k=1: negatives',neg[:10],'zeros n>=2',zero[:10])
print('Conj40 k=1 negatives',[n for n in range(N+1) if S[n]<0][:20],'zeros n>=4',[n for n in range(4,N+1) if S[n]==0][:20])
# identity check: Conj41 sum == S_k/(q,q^4;q^5) for k=1..4 (n<=N), and Conj41 sign/strictness for k=1..4
for k in range(1,5):
    T=[0]*(N+1)
    for j in range(-(k-1),k+1):
        e=j*(3*j-1)//2
        if e<=N: T[e]+=(1 if j%2==0 else -1)
    c=[0]*(N+1)
    for i,t in enumerate(T):
        if t:
            for n in range(i,N+1): c[n]+=t*A[n-i]
    c=[(-1)**(k-1)*(c[n]-theta[n]) for n in range(N+1)]
    P=mul_prod_inv(T,range(1,N+1)); P[0]-=1
    S=[(-1)**(k-1)*x for x in mul_prod(P,[m for m in range(1,N+1) if m%7 in (0,1,6)])]
    R=mul_prod_inv(S,[m for m in range(1,N+1) if m%5 in (1,4)])
    a=k*(3*k+1)//2
    print("k",k,"identity",R==c,[n for n in range(N+1) if R[n]!=c[n]][:5],'neg',[n for n in range(N+1) if c[n]<0][:5],
          'nonstrict where required',[n for n in range(N+1) if (n==a or n>=a+2) and c[n]<=0][:5],
          'Conj40 neg',[n for n in range(N+1) if S[n]<0][:5])
