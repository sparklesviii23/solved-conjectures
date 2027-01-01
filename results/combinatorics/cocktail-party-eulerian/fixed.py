from functools import cache
from itertools import combinations
@cache
def f(single,pairs):
    # -1 means no exposed partner. Otherwise remove that partner now.
    if not pairs:return int(single in (-1,0))
    if single<0:
        k,t=pairs[-1]
        pairs=pairs[:-1]
    else:
        k,t=single,-1
    m=len(pairs)*2
    if not 0<=k<=m:return 0
    rem=[z for p in pairs for z in p]
    val=0
    # The chosen neighbors point toward the vertex being removed.
    for use in combinations(range(m),m-k):
        y=rem.copy()
        for i in use:
            if not y[i]:break
            y[i]-=1
        else:
            if max(y,default=0)>max(0,m-2+(t>=0)):continue
            val+=f(t,tuple(sorted((min(a,b),max(a,b)) for a,b in zip(y[::2],y[1::2]))))
    return val
def calc(n):
    return f(-1,((n-1,n-1),)*n)
