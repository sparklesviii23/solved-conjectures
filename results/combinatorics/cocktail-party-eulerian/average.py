from math import comb
from functools import cache
from collections import Counter

@cache
def ways(pending, s):
    if not s:
        return int(pending in (-1,0))
    if s[0]<0 or s[-1]>=len(s):return 0
    if pending==-1:
        # The largest demand vertex gets one of the other vertices as partner.
        return sum(m*remove(s[-1],t,s[:i]+s[i+1:-1]) for t,m in Counter(s[:-1]).items() for i in [s.index(t)])
    return remove(pending,-1,s)

def remove(k,other,s):
    if not 0<=k<=len(s): return 0
    c=list(Counter(s).items())
    def distribute(i,loss,child):
        if i==len(c):return ways(other,child) if not loss else 0
        v,m=c[i]
        lo=max(0,loss+len(child)+m-len(s))
        hi=min(loss,m) if v else 0
        return sum(comb(m,j)*distribute(i+1,loss-j,child+(v-1,)*j+(v,)*(m-j)) for j in range(lo,hi+1))
    return distribute(0,len(s)-k,())

def weighted(n):return ways(-1,(n-1,)*(2*n))
