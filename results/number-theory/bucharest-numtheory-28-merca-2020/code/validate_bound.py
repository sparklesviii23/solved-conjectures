# Validates the analytic model used in proof.py: for all k<=12, n<=N:  V(n,k)-(I+1)B <= h_k(n) <= V(n,k)+(I+1)B
exec(open('bound_explore.py').read().split('worst={}')[0])
N=6000
def inv(a,parts):
    a=a[:]
    for m in parts:
        for i in range(m,N+1): a[i]+=a[i-m]
    return a
def V(n,k):
    I=0
    while e(k,I+1)<=n: I+=1
    x=n-e(k,I); d=2*I+2*k+1
    VI=Mfun(n,k,I) if x>=d-1 else Fr((x+1)*(x+8),30)
    return A(n,k,0)-(-1)**I*A(n,k,I)+(-1)**I*VI, I
ok=True
for k in range(1,13):
    a=[0]*(N+1); i=0
    while e(k,i)<=N:
        s=1 if i%2==0 else -1; a[e(k,i)]+=s
        if e(k,i)+2*i+2*k+1<=N: a[e(k,i)+2*i+2*k+1]-=s
        i+=1
    h=inv(a,[1,3,5])
    for n in range(N+1):
        v,I=V(n,k)
        if not (v-(I+1)*B<=h[n]<=v+(I+1)*B): ok=False; print('violation',k,n,h[n],float(v)); break
print('bound model valid' if ok else 'MODEL BROKEN')
