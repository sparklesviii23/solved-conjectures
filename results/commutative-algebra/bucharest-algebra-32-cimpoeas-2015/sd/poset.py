# Poset P_{T/I} for I = ideal of independent sets of G (Cimpoeas 1511.06974, Sec. 2).
# Variables: bit i = s_{i+1}, bit n+i = t_{i+1}. m_S = prod_{i in S} s_i prod_{i not in S} t_i.
from math import comb
def parse(line):
    a=list(map(int,line.split())); n,m=a[0],a[1]; return n,[(a[2+2*i],a[3+2*i]) for i in range(m)]
def indsets(n,E):
    return [S for S in range(1<<n) if not any(S>>u&1 and S>>v&1 for u,v in E)]
def gens(n,E):
    full=(1<<n)-1
    return [S | ((full&~S)<<n) for S in indsets(n,E)]          # squarefree generator supports
def poset(n,E):
    G=gens(n,E); return [H for H in range(1<<(2*n)) if not any(H&u==u for u in G)]
def gamma(n,g):
    return max(d for d in range(0,2*n) if comb(3*n-d-1,n)>=g)
pc=lambda x: bin(x).count('1')
