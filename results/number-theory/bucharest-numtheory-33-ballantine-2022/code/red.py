N=3000  # Sturm bound needs n <= 768
def f(k):
    a=[0]*(N+1); a[0]=1
    for m in range(1,N//k+1):
        s=k*m
        for n in range(N,s-1,-1): a[n]-=a[n-s]
    return a
def inv(a):
    b=[0]*(N+1); b[0]=1
    for n in range(1,N+1):
        s=0
        for i in range(1,n+1):
            if a[i]: s-=a[i]*b[n-i]
        b[n]=s
    return b
def mul(a,b):
    c=[0]*(N+1)
    for i,x in enumerate(a):
        if x:
            for j in range(N+1-i): c[i+j]+=x*b[j]
    return c
F={k:f(k) for k in (1,2,3,4,6,8,12,16,24,48)}
I={k:inv(F[k]) for k in F}
def eq(d):
    r=[1]+[0]*N
    for k,e in d.items():
        for _ in range(abs(e)): r=mul(r,F[k] if e>0 else I[k])
    return r
# Xia-Yao dissections
lhs=eq({3:1,1:-1})
ev=eq({4:1,6:1,16:1,24:2,2:-2,8:-1,12:-1,48:-1}); od=eq({6:1,8:2,48:1,2:-2,16:-1,24:-1})
print('f3/f1 dissection ok:', all(lhs[n]==(ev[n] if n%2==0 else od[n-1]) for n in range(N)))
lhs=eq({1:1,3:-1})
ev=eq({2:1,16:1,24:2,6:-2,8:-1,48:-1}); od=eq({2:1,8:2,12:1,48:1,4:-1,6:-2,16:-1,24:-1})
print('f1/f3 dissection ok:', all(lhs[n]==(ev[n] if n%2==0 else -od[n-1]) for n in range(N)))
phi=[0]*(N+1)
for k in range(-60,61):
    if k*k<=N: phi[k*k]+=1
phi3=[0]*(N+1)
for k in range(-40,41):
    if 3*k*k<=N: phi3[3*k*k]+=1
S=[a+b for a,b in zip(phi,phi3)]
X=mul(S,F[1])
Pe=[0]*(N+1)
for j in range(-80,81,2):
    e=j*(3*j+1)//2
    if 0<=e<=N: Pe[e]+=1
print('(phi+phi3) f1 == 2Pe mod 4:', all((X[n]-2*Pe[n])%4==0 for n in range(N+1)))
print('X[:40]=',X[:40])
