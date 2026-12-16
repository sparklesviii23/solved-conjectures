# Ballantine–Merca 2302.01253, Conj 4 (b6, triangular numbers) and Conj 1 (p, j(j+1)) checks; see notes.md of NUMTHEORY-34/35.
import sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 2000
K=int(sys.argv[2]) if len(sys.argv)>2 else 10
rho=lambda j:-2 if j%3==1 else 1
T=lambda j:j*(j+1)//2
def inv(a,parts):
    a=a[:]
    for m in parts:
        for i in range(m,N+1): a[i]+=a[i-m]
    return a
one=[1]+[0]*N
b6=inv(one,[m for m in range(1,N+1) if m%6])
p=inv(one,range(1,N+1))
Q2=[0]*(N+1); Q2[0]=1
for m in range(1,N+1):
    if m%6 not in (2,4):
        for i in range(N,m-1,-1): Q2[i]+=Q2[i-m]
beta=[0]*(N+1)
for m in range(-60,61):
    v=m*(3*m-2)
    if 0<=v<=N: beta[v]+=(-1)**(m%2)
def trunc(f,step,J,n):  # sum_{j=0}^{J} rho_j f(n - step*T_j)
    return sum(rho(j)*f[n-step*T(j)] for j in range(J+1) if step*T(j)<=n)
# Theorem 6 / Theorem 8(i) of the paper (full sums)
assert all(trunc(b6,1,200,n)==beta[n] for n in range(N+1))
assert all(trunc(p,2,200,n)==Q2[n] for n in range(N+1))
print('full-sum identities (paper Thm 6, Thm 8(i)) hold n<=%d'%N)
res={}
for k in range(0,K+1):
    c4i=[trunc(b6,1,3*k,n)-beta[n] for n in range(N+1)]
    c4ii=[beta[n]-trunc(b6,1,3*k+2,n) for n in range(N+1)]
    c4iic=[beta[n]-trunc(b6,1,3*k+1,n) for n in range(N+1)]
    c1i=[trunc(p,2,3*k,n)-Q2[n] for n in range(N+1)]
    c1ii=[Q2[n]-trunc(p,2,3*k+1,n) for n in range(N+1)]
    print('k=%d'%k,
      'C4(i) neg',[n for n in range(N+1) if c4i[n]<0][:3],'nonstrict n>=T(3k+1)',[n for n in range(T(3*k+1),N+1) if c4i[n]<=0][:3],
      '| C4(ii) printed neg',[n for n in range(N+1) if c4ii[n]<0][:3],'nonstrict n>=T(3k+2)',[n for n in range(T(3*k+2),N+1) if c4ii[n]<=0][:5],
      '| C4(ii) upper 3k+1: neg',[n for n in range(N+1) if c4iic[n]<0][:3],'nonstrict',[n for n in range(T(3*k+2),N+1) if c4iic[n]<=0][:3],
      '| C1(i) neg',[n for n in range(N+1) if c1i[n]<0][:3],'nonstrict',[n for n in range(2*T(3*k+1),N+1) if c1i[n]<=0][:3],
      '| C1(ii) neg',[n for n in range(N+1) if c1ii[n]<0][:3],'nonstrict',[n for n in range(2*T(3*k+2),N+1) if c1ii[n]<=0][:3])
