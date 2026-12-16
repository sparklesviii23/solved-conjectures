# Ballantine-Merca-Radu 2212.09810 Conjecture 1: m=1 mod 24, all prime divisors = 1,5,7,11 mod 24;
# m = prod p_i^{a_i} (p_i in P, k of them) * prod q_i^{b_i} (q_i not in P, n of them); B(m)=#{i: b_i = 0 mod 3}.
# Claim: N2(m) = #primitive (x,y) in Z^2 with x^2+216y^2=m equals (2^{n+k+1} + 2^{B+k+2} (-1)^{n-B})/3.
# P = primes p such that x^2+216y^2 = j p has a primitive solution for some j in {1,4,8}.
import sys, math
M=int(sys.argv[1]) if len(sys.argv)>1 else 300000
def prim_count(m):
    c=0; y=0
    while 216*y*y<=m:
        r=m-216*y*y; x=math.isqrt(r)
        if x*x==r and math.gcd(x,y)==1:
            c+= (1 if x==0 else 2)*(1 if y==0 else 2)
        y+=1
    return c
spf=list(range(8*M+1))
for i in range(2,int((8*M)**.5)+1):
    if spf[i]==i:
        for j in range(i*i,8*M+1,i):
            if spf[j]==j: spf[j]=i
inP={}
def isP(p):
    if p not in inP: inP[p]=any(prim_count(j*p)>0 for j in (1,4,8))
    return inP[p]
bad=[];tested=0
for m in range(25,M+1,24):
    f={}; t=m
    while t>1:
        q=spf[t]; f[q]=f.get(q,0)+1; t//=q
    if any(q%24 not in (1,5,7,11) for q in f): continue
    k=sum(1 for q in f if isP(q)); qs=[e for q,e in f.items() if not isP(q)]; n=len(qs)
    B=sum(1 for e in qs if e%3==0)
    pred=(2**(n+k+1)+2**(B+k+2)*(-1)**(n-B))
    assert pred%3==0
    pred//=3
    act=prim_count(m); tested+=1
    if act!=pred: bad.append((m,f,act,pred))
print('m<=%d, tested %d admissible m; mismatches:'%(M,tested),len(bad),bad[:8])
