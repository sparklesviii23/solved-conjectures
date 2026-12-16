# b3e(2n), b3o(2n) mod 2 vs explicit representation counts (all n <= H)
import math,sys
M=int(sys.argv[1]); H=M//2
def ser(sign):
    A=[0]*(M+1); A[0]=1
    for k in range(1,M+1):
        if k%3==0: continue
        for n in range(k,M+1): A[n]=(A[n]+sign*A[n-k])%4
    return A
A=ser(1); B=ser(-1)
E=[((A[n]+B[n])%4)//2 for n in range(M+1)]; O=[((A[n]-B[n])%4)//2 for n in range(M+1)]
def c(n,cls):  # #{k>=0 (k=0 or 3 not| k), m>=1, m mod 12 in cls : 24k^2+m^2 = 24n+1}
    N=24*n+1; t=0; k=0
    while 24*k*k<=N:
        if k==0 or k%3:
            r=N-24*k*k; m=math.isqrt(r)
            if m*m==r and m%12 in cls: t+=1
        k+=1
    return t
okE=all(E[2*n]==c(n,(1,11))%2 for n in range(H+1))
okO=all(O[2*n]==c(n,(5,7))%2 for n in range(H+1))
print('b3e(2n) == #{24k^2+m^2, m=+-1 mod 12} mod 2:',okE,' b3o(2n) == same with m=+-5:',okO,' n<=',H)
# Borwein b(q)=f1^3/f3 mod 2 == 1+T(q)+T(q^9)
N=2000
f=[0]*(N+1); f[0]=1
for k in range(1,N+1):
    for n in range(N,k-1,-1): f[n]-=f[n-k]
f3=[0]*(N+1)
for i in range(0,N//3+1): f3[3*i]=f[i]
def mul(a,b):
    r=[0]*(N+1)
    for i,x in enumerate(a):
        if x:
            for j in range(N+1-i): r[i+j]+=x*b[j]
    return r
inv=[0]*(N+1); inv[0]=1
for n in range(1,N+1): inv[n]=-sum(f3[i]*inv[n-i] for i in range(1,n+1) if f3[i])
b=mul(mul(mul(f,f),f),inv)
tgt=[0]*(N+1); tgt[0]=1
for k in range(1,50):
    if k*k<=N: tgt[k*k]+=1
    if 9*k*k<=N: tgt[9*k*k]+=1
print('f1^3/f3 == 1+T(q)+T(q^9) mod 2 to q^%d:'%N, all((b[n]-tgt[n])%2==0 for n in range(N+1)))
