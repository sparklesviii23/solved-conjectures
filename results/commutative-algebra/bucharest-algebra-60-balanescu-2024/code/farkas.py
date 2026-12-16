# Find sparse Farkas certificates: y >= 0 on n+1 indices k with sum_k y_k beta^d_k(h) = -h(0) for every polynomial h of degree <= n.
import sys, itertools
from fractions import Fraction as Fr
from math import comb
exec(open('lpc.py').read().split('def feasible')[0])
def solve(M,b):
    n=len(M); A=[row[:]+[bb] for row,bb in zip(M,b)]
    for c in range(n):
        p=next((r for r in range(c,n) if A[r][c]!=0),None)
        if p is None: return None
        A[c],A[p]=A[p],A[c]; pv=A[c][c]; A[c]=[x/pv for x in A[c]]
        for r in range(n):
            if r!=c and A[r][c]!=0:
                f=A[r][c]; A[r]=[x-f*y for x,y in zip(A[r],A[c])]
    return [A[i][-1] for i in range(n)]
n=int(sys.argv[1]); d=int(sys.argv[2]) if len(sys.argv)>2 else 4*n+1
G=[[Fr(gamma(d,k,i)) for i in range(n+1)] for k in range(d+1)]
sols=[]
for S in itertools.combinations(range(d+1),n+1):
    M=[[G[k][i] for k in S] for i in range(n+1)]
    y=solve(M,[Fr(-1)]+[Fr(0)]*n)
    if y and all(v>=0 for v in y): sols.append((S,y))
print('n',n,'d',d,'certificates',len(sols))
for S,y in sols[:4]: print(' k-set',S,'y',[str(v) for v in y])
