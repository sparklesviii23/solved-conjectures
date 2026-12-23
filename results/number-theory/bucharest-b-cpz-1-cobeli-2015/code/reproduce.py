"""Reproduce numerical claims of arXiv:1511.04315 that the soliton analysis relies on."""
from math import gcd
def Z(a,b): g=gcd(a,b); return a*b//(g*g)
K=40
T=[list(range(1,K+1))]
for j in range(1,K): T.append([Z(T[-1][k],T[-1][k+1]) for k in range(len(T[-1])-1)])
print("Figure 1 rows (first 12 entries):")
for j in range(12): print(' ',T[j][:12-j])
W=[T[j][0] for j in range(15)]
print("W_N* first 15:",W, W==[1,2,3,6,5,15,105,70,1,5,33,55,65,273,1001])
# exponent recurrence check: v_p(Z(a,b)) = |v_p(a)-v_p(b)|
def vp(n,p):
    c=0
    while n%p==0: n//=p; c+=1
    return c
ok=all(vp(T[j][k],p)==(vp(1+k,p) if j==0 else abs(vp(T[j-1][k],p)-vp(T[j-1][k+1],p))) for p in (2,3,5,7) for j in range(K) for k in range(K-j))
print("exponent recurrence holds on T(40) for p=2,3,5,7:",ok)
# periods pi_p of v_p(T_P): rows are p-periodic in k; row_{j+1}[k]=row_j[k] xor row_j[k+1]
def period(p):
    r=tuple(1 if (k+1)%p==0 else 0 for k in range(p))   # row 1 of v_p(T_P), one period
    step=lambda r: tuple(r[k]^r[(k+1)%p] for k in range(p))
    r=step(r); seen={}; j=2
    while r not in seen: seen[r]=j; r=step(r); j+=1
    return j-seen[r], seen[r]
for p,claim in ((2,1),(3,3),(5,15),(7,7),(11,341),(13,819),(17,255),(19,9709),(31,31),(127,127)):
    per,start=period(p); print(f"pi_{p} = {per} (periodic from row {start}); paper: {claim}", per==claim)
