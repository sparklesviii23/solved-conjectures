# decision-tree (min/max queries per block) lower bound for HS(w+1,j)
import sys
from functools import lru_cache
sys.setrecursionlimit(100000)
w=int(sys.argv[1]); j=int(sys.argv[2]); allowU=int(sys.argv[3])
nb=j+1
size=[w]*j+[w+1]
def h(m): return (m+1)//2
# status: ('U',) ('m',a) ('M',b) ('B',a,b)
def amax(i,s):
    t=s[0]
    if t=='U': return size[i]-1
    if t=='m': return s[1]
    if t=='M': return s[1]
    return s[1]
def amin(i,s):
    t=s[0]
    if t in('U','M'): return 0
    return s[1]
def bmin(i,s):
    t=s[0]
    if t=='U': return 0
    if t=='m': return s[1]
    if t=='M': return s[1]
    return s[2]
def bmax(i,s):
    t=s[0]
    if t in('U','m'): return size[i]-1
    if t=='M': return s[1]
    return s[2]
def contrib(i,s):
    t=s[0]
    if t=='U': return h(size[i]) if allowU else -99
    if t=='m': return size[i]-s[1]
    if t=='M': return s[1]+1
    return s[2]-s[1]+1
INF=999
@lru_cache(maxsize=None)
def val(st):
    allok=True; dead=False
    for i in range(nb):
        k=(i+1)%nb
        strict = (i==nb-1)  # closing: a_0 < b_j
        # constraint a_k <= b_i  (or a_0 < b_j)
        if strict:
            ok = amax(k,st[k]) < bmin(i,st[i]); never = amin(k,st[k]) >= bmax(i,st[i])
        else:
            ok = amax(k,st[k]) <= bmin(i,st[i]); never = amin(k,st[k]) > bmax(i,st[i])
        if never: dead=True
        if not ok: allok=False
    if dead: return INF
    best=-INF
    if allok:
        best=sum(contrib(i,st[i]) for i in range(nb))
        if best>=w+1: return best
    for i in range(nb):
        s=st[i]
        opts=[]
        if s[0]=='U':
            opts.append([('m',a) for a in range(size[i])])
            opts.append([('M',b) for b in range(size[i])])
        elif s[0]=='m':
            opts.append([('B',s[1],b) for b in range(s[1],size[i])])
        elif s[0]=='M':
            opts.append([('B',a,s[1]) for a in range(0,s[1]+1)])
        for ch in opts:
            v=INF
            for c in ch:
                st2=st[:i]+(c,)+st[i+1:]
                v=min(v,val(st2))
                if v<=best: break
            if v>best: best=v
            if best>=w+1: return best
    return best
v=val(tuple([('U',)]*nb))
print('w',w,'j',j,'allowU',allowU,'value',v,'need',w+1,'OK' if v>=w+1 else 'FAIL')
