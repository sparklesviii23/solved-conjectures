from functools import lru_cache as memo
from itertools import combinations
def mex(S):
    x=0
    while x in S:x+=1
    return x
class Arm:
    def __init__(self,l,arms=()):
        self.desc = str(l) + ("[" + "".join(map(str,arms)) + "]" if arms else "")
        edges=[];N=1
        def path(v,k):
            nonlocal N
            for _ in range(k):
                w=N;N+=1;edges.append((v,w));v=w
            return v
        v=path(0,l)
        for k in arms:path(v,k)
        n=len(edges); self.n=n; bits=[1<<i for i in range(n)]
        out=[0]*N;inc=[0]*N
        for (u,v),b in zip(edges,bits):out[u]|=b;inc[v]|=b
        constraints=[[] for _ in bits]
        for z,(u,v) in enumerate(edges):
            for w in (u,v):
                if (out[w]|inc[w]).bit_count()>1: constraints[z].append((out[w],inc[w]))
        @memo(None)
        def options(s):
            plus,minus=s;se=[]
            for z,b in enumerate(bits):
                if (plus|minus)&b:continue
                for p,m in ((plus|b,minus),(plus,minus|b)):
                    if all((~(p|m)&(o|i)) or ((p&o or m&i) and (m&o or p&i)) for o,i in constraints[z]):
                        se.append((p,m))
            return tuple(se)
        @memo(None)
        def gr(s):return mex({gr(t) for t in options(s)})
        self.op=options;self.g=gr
E=(0,0)
def protected(arms,certificate=False):
    a=tuple(arms);state=tuple(E for _ in a)
    def replace(s,i,y):return s[:i]+(y,)+s[i+1:]
    def safe(s):
        return not(all(p&1 for p,m in s) or all(m&1 for p,m in s))
    from functools import reduce
    from operator import xor
    def value(s):return reduce(xor,(u.g(v) for u,v in zip(a,s)),0)
    @memo(None)
    def prot(s):
        if not safe(s) or value(s):return False
        for i,b in enumerate(a):
            for x in b.op(s[i]):
                t=replace(s,i,x)
                if not any(prot(replace(t,j,y)) for j,c in enumerate(a) for y in c.op(t[j])):return False
        return True
    b=prot(state)
    if certificate and b:
        seen={state};todo=[state];k=0
        while todo:
            s=todo.pop();assert safe(s)
            for i,b in enumerate(a):
                for x in b.op(s[i]):
                    t=replace(s,i,x)
                    u=next(replace(t,j,y) for j,c in enumerate(a) for y in c.op(t[j]) if prot(replace(t,j,y)))
                    if u not in seen:seen.add(u);todo.append(u)
                    k+=1
        return True,len(seen),k
    return b,prot.cache_info().currsize
A=[Arm(i) for i in (1,2,3)]+[Arm(j,bc) for j in (1,2) for bc in ((1,2),(1,3),(2,3))]

if __name__=='__main__':
    import sys
    for b in A: print(b.desc,b.g(E),flush=True)
    threshold=int(sys.argv[1]) if len(sys.argv)>1 else 12
    from functools import reduce
    from operator import xor
    for k in range(2,len(A)+1):
        for a in combinations(A,k):
            if sum(b.n for b in a)>threshold or (k>3 and all(b in a for b in A[:3])) or reduce(xor,(b.g(E) for b in a),0):continue
            print(' '.join(b.desc for b in a),sum(b.n for b in a),protected(a,True),flush=True)

