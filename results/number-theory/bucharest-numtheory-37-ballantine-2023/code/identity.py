# Replay: python3 -I code/identity.py
# Checks F := Q2 (1-q^3)(1-q^5)(1-q^7) = (1+q)(1-q^10)(1-q^14) G / (q^18;q^12)_inf,
# G = prod_{odd o>=9}(1+q^o) = sum_k q^{k^2+8k}/(q^2;q^2)_k, up to q^2000.
M=2000
def mul(a,e,s):
    c=a[:]
    for n in range(M,e-1,-1): c[n]+=s*a[n-e]
    return c
def div(a,e):
    c=a[:]
    for n in range(e,M+1): c[n]+=c[n-e]
    return c
Q=[0]*(M+1); Q[0]=1
for e in range(1,M+1,2): Q=div(Q,e)
for r in (2,10):
    e=r
    while e<=M: Q=mul(Q,e,-1); e+=12
F1=mul(mul(mul(Q,3,-1),5,-1),7,-1)
G=[0]*(M+1); G[0]=1
for o in range(9,M+1,2): G=mul(G,o,1)
G2=[0]*(M+1)
for k in range(0,60):
    e=k*k+8*k
    if e>M: break
    t=[0]*(M+1); t[e]=1
    for i in range(1,k+1): t=div(t,2*i)
    G2=[x+y for x,y in zip(G2,t)]
F2=mul(mul(mul(G,1,1),10,-1),14,-1)
e=18
while e<=M: F2=div(F2,e); e+=12
print('F identity:',F1==F2,' G series identity:',G==G2,' min F:',min(F1))
