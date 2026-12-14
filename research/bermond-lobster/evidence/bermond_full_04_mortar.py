"""04_mortar: positives with repeated six-rich bridges before holes. Python 3.10+, assertions on."""
from collections import defaultdict
from functools import lru_cache

def front():
    """Finite language inclusion for 04_positiveprefix. Python 3.10+, assertions on.
    First automaton: 04_children S and paired-extra moves, including deferred marks.
    Second automaton: 03_anyzero (no J needed here); boundary sets are projected by equal masks and debt.
    """
    from functools import lru_cache
    from collections import defaultdict
    
    # Relative vacancy masks: symmetric differences from the filled negative rays.
    D=(4,2,2)
    CAP=12
    Z=((),(),(),())
    advance=(1,1,0)
    pair=(2,1,1)
    none=(0,0,0)
    
    def marks(s,delta,add,B):
        out=[]
        for v,d,b,p in zip(s,D,delta,add):
            if p is not None:
                if not (-d <= p < d+b): return None
                if (p<0) != (p in v): return None
                used=set(v) ^ {p}
            else: used=set(v)
            new=tuple(sorted(x-b for x in used.symmetric_difference(range(b))))
            if any(abs(x+0.5)>d for x in new): return None
            out.append(new)
        debt=tuple(sorted(B.items()))
        if sum(abs(2*x+1) for v in out for x in v)+len([x for x in B if x])>CAP:
            return None
        return tuple(out)+(debt,)
    
    @lru_cache(None)
    def details(s,op):
        if op=='Y' or isinstance(op,int):
            chosen=(None,0,None) if op=='Y' else (op,None,None)
            z=marks(s,none,chosen,dict(s[3]))
            return () if z is None else ((z,None,None),)
        delta={'S':advance,'X':none,'E':pair}[op]
        out=[]
        for b in range(-3,4):
            # Record nominal counts consumed minus actual assignments.
            B=dict(s[3])
            B[0]=B.get(0,0)+1
            B[b]=B.get(b,0)-1
            if op=='S':B={h-1:v for h,v in B.items()}
            B={h:v for h,v in B.items() if v}
            assert sum(B.values())==0
            if any(abs(h)>3 or (h<0 and v!=1) or (h>0 and v!=-1) for h,v in B.items()):
                continue
            if sum(h>0 for h in B)>2:continue
            for a in range(-D[0],D[0]+delta[0]):
                pos=(a,(a+b)//2,None) if (a+b)%2==0 else (a,None,(a-b-1)//2)
                z=marks(s,delta,pos,B)
                if z is not None:out.append((z,b,a))
        return tuple(out)
    
    options={0:['S','X','Y'],1:['S','E'],2:['S',*range(-D[0],D[0])]}
    Q=[Z]
    phase={Z:0}
    incoming=defaultdict(set)
    for s in Q:
        for op in options[phase[s]]:
            for z,b,a in details(s,op):
                target=phase[s] if op=='S' else 2 if op=='Y' else 0 if op=='E' else 1
                if z not in phase:
                    Q.append(z)
                    phase[z]=target
                assert phase[z]==target
                incoming[z].add(s)
    def terminal(s):
        t,j,f,B=s
        w=phase[s]
        if w not in (0,1) or t!=tuple(range(w)) or B:return False
        for u in range(-5,6):
            v=w-1-u
            if ((u<0) != (u in j)) == ((v<0) != (v in f)):return False
        return True
    todo=[s for s in Q if terminal(s)]
    alive=set(todo)
    goals=set(range(len(todo)))
    print('goals',len(todo))
    for z in todo:
        for s in incoming[z]-alive:
            alive.add(s)
            todo.append(s)
    print('states',len(Q),len(alive),[sum(phase[z]==p for z in alive) for p in (0,1,2)],flush=True)
    rank={s:k for k,s in enumerate(todo)}
    G=[{op:{rank[z] for z,b,a in details(s,op) if z in rank} for op in options[phase[s]]}
        for s in todo]
    def apply(X,op):
        return set().union(*(G[s][op] for s in X))
    
    @lru_cache(None)
    def simple(s,k):
        if not k:return {s}
        return apply(simple(s,k-1),'S')
    
    loop={k:{s for s in range(len(G)) if s in simple(s,k)} for k in (4,8)}
    
    @lru_cache(None)
    def path(s,k,period):
        if not period:return simple(s,k)
        if not k:return {s} & loop[period]
        return (simple(s,k) & loop[period]) | apply(path(s,k-1,period),'S')
    
    def stretch(X,k,period=0):
        return set().union(*(path(s,k,period) for s in X))
    
    @lru_cache(None)
    def step(s,k):
        if k<0:return (G[s]['S'],False)
        long=k>8
        U=stretch(G[s]['X'],k,8 if long else 0)
        for a in range(k+1):
            r=2*a-k
            if -D[0]<=r<D[0]:
                W=apply(path(s,a,4 if long else 0),'Y')
                W=stretch(W,k-a,4 if long else 0)
                U.update(apply(W,r))
        return apply(U,'E'), bool(U & goals)
    
    def morph(X,k):
        return set().union(*(step(s,k)[0] for s in X)), any(step(s,k)[1] for s in X)
    
    def nextpar(p,k):
        if k>=0: p^=1^(1<<(k%4))
        for _ in range(1 if k<0 else k%4):
            p=(p>>1)|((p&1)<<3)
        return min(p,p^15)
    
    cases=[(0,{0})]
    seen=[[] for _ in range(8)]
    oddchecks=evenchecks=0
    for p,X in cases:
        for k in range(-1,17):
            q=nextpar(p,k)
            Y,odd=morph(X,k)
            if k>0 and q in (0,6):
                oddchecks+=1
                assert odd
            if k<0 and q==3:
                evenchecks+=1
                assert Y & goals
            assert Y
            if not q and k<0:assert 0 in Y
            if not q and 0 in Y:continue
            if any(L<=Y for L in seen[q]):continue
            seen[q]=[L for L in seen[q] if not Y<L]
            seen[q].append(Y)
            cases.append((q,Y))
    print('cases',len(cases),max(len(X) for p,X in cases),sum(len(X) for p,X in cases)-1,[len(v) for v in seen])
    print('terminal checks odd/even',oddchecks,evenchecks)
    
    
    assert len(cases)==646 and rank[Z]==0
    pre= [(p,{todo[v] for v in X}) for p,F in enumerate(seen) for X in F] + [(0,{Z})]
    
    def propagate(p,L):
        X={rank[s]for s in L if s in rank}
        assert X and all(phase[todo[x]]==0 for x in X)
        if p==0 and 0 in X:return
        if any(Y<=X for Y in seen[p]):return
        seen[p]=[Y for Y in seen[p] if not X<Y]+[X]
        cases.append((p,X))
    def check():
        orig=len(cases)
        for j,(p,X) in enumerate(cases):
            if j<646 or any(U<X for U in seen[p]):continue
            for k in range(-1,17):
                q=nextpar(p,k)
                Y,odd=morph(X,k)
                assert Y
                if not q and 0 in Y:continue
                if any(L<=Y for L in seen[q]):continue
                seen[q]=[L for L in seen[q] if not Y<L]+[Y]
                cases.append((q,Y))
        print("positive bridge",orig,len(cases),[len(F)for F in seen],flush=True)
        return [(p,{todo[v]for v in X}) for p,F in enumerate(seen)for X in F]+[(0,{Z})]
    return pre,propagate,check
pre,propagate,check=front()
"""Many-hole folded F theorem in 03_anyzero.md. Python 3.10+, run without -O.
Independent of tree size; no external packages. Signs and masks follow 04_twogap.
"""
for m in range(4):
    for w in (0,1):
        a=(0,1,1,0) if (m+w)%2 else (0,0,1,1)
        good=[]
        for p in range(8):
            c=((p<<m | p>>(4-m))&15)^((1<<m)-1)
            if c.bit_count()%2!=(m+w)%2:continue
            if sum(((c>>j)&1)*a[j] for j in range(4))%2==0:good.append(p)
        assert tuple(good)==((1,7) if w else (0,3))


from functools import lru_cache
from collections import defaultdict

# Relative vacancy masks: symmetric differences from the filled negative rays.
D=(4,2,3)
CAP=13
Z=((),(),(),())
advance=(1,1,0)
pair=(2,1,1)
none=(0,0,0)

def marks(s,delta,add,B):
    out=[]
    for v,d,b,p in zip(s,D,delta,add):
        if p is not None:
            if not (-d <= p < d+b): return None
            if (p<0) != (p in v): return None
            used=set(v) ^ {p}
        else: used=set(v)
        new=tuple(sorted(x-b for x in used.symmetric_difference(range(b))))
        if any(abs(x+0.5)>d for x in new): return None
        out.append(new)
    debt=tuple(sorted(B.items()))
    if sum(abs(2*x+1) for v in out for x in v)+len([x for x in B if x])>CAP:
        return None
    return tuple(out)+(debt,)

@lru_cache(None)
def details(s,op):
    delta={'J':advance,'H':advance,'S':advance,'X':none,'E':pair}[op]
    out=[]
    for b in range(-4,4):
        # Record nominal counts consumed minus actual assignments.
        B=dict(s[3])
        h0=-2 if op=='H' else -1 if op=='J' else 0
        B[h0]=B.get(h0,0)+1
        B[b]=B.get(b,0)-1
        if op in ('S','H','J'):B={h-1:v for h,v in B.items()}
        B={h:v for h,v in B.items() if v}
        assert sum(B.values())==0
        if B!={-2:-1,-1:1} and any(h< -4 or h>3 or (h<0 and v!=1 and not(h==-2 and v==2)) or (h>0 and v!=-1) for h,v in B.items()):
            continue
        if sum(h>0 for h in B)>2:continue
        for a in range(-D[0],D[0]+delta[0]):
            pos=(a,(a+b)//2,None) if (a+b)%2==0 else (a,None,(a-b-1)//2)
            z=marks(s,delta,pos,B)
            if z is not None:out.append((z,b,a))
    return tuple(out)

options={0:['S','H','J','X'],1:['S','H','J','E']}
Q=[Z]
phase={Z:0}
incoming=defaultdict(set)
for s in Q:
    for op in options[phase[s]]:
        for z,b,a in details(s,op):
            target=phase[s] if op in ('S','H','J') else 0 if op=='E' else 1
            if z not in phase:
                Q.append(z)
                phase[z]=target
            assert phase[z]==target
            incoming[z].add(s)

def terminal(s):
    t,j,f,B=s
    w=phase[s]
    if w not in (0,1) or t!=tuple(range(w)) or B:return False
    for u in range(-5,6):
        v=w-1-u
        if ((u<0) != (u in j)) == ((v<0) != (v in f)):return False
    return True
todo=[s for s in Q if terminal(s)]
alive=set(todo)
goals=set(range(len(todo)))
print('goals',len(todo))

for z in todo:
    for s in incoming[z]-alive:
        alive.add(s)
        todo.append(s)
print('states',len(Q),len(alive),[sum(phase[z]==p for z in alive) for p in (0,1)],flush=True)
rank={s:k for k,s in enumerate(todo)}
G=[{op:{rank[z] for z,b,a in details(s,op) if z in rank} for op in options[phase[s]]}
    for s in todo]
def apply(X,op):
 return set().union(*(G[s][op] for s in X))

def sig(p,t):
 if t=='H':p^=5
 if t=='J':p^=9
 if t in ('S','H','J'):p=(p>>1)|((p&1)<<3)
 else:p^=1
 return min(p,p^15)





def getseed():
    seeds=defaultdict(list)
    for p,L in pre:
        X={rank[s] for s in L if s in rank}
        assert X
        if any(Y<=X for Y in seeds[p]):continue
        seeds[p]=[Y for Y in seeds[p]if not X<Y]+[X]
    print("prefix",sum(map(len,seeds.values())),flush=True)
    return [(p,X,0,0,0) for p,T in seeds.items()for X in T]


def one(length=6,post=1):
    # length quotas, then a gap. post counts the gap and any extra quotas
    # before projection. The first quota after projection is always rich.
    seeds=getseed()
    cases=[(p,X,0)for p,X,*_ in seeds]
    seen=defaultdict(list)
    bridge=defaultdict(list)
    stops=0
    def put(q,V,j):
        assert V,(p,len(X),i,q,j)
        if j==length and q in (0,1,3,7):
            nonlocal stops
            assert V&goals,(p,len(X),i,q,j,'stop')
            stops+=1
        if j==length+post:
            z=sig(q,"E") if q.bit_count()%2 else q
            W=apply(V,"E")if z!=q else V
            if not any(Y<=W for Y in bridge[z]):
                bridge[z]=[Y for Y in bridge[z] if not W<Y]+[W]
            return
        if any(U<=V for U in seen[q,j]):return
        seen[q,j]=[U for U in seen[q,j]if not V<U]+[V]
        cases.append((q,V,j))
    for p,X,i in cases:
        if any(T<X for T in seen[p,i]): continue
        if i==length:
            put(sig(p,"H"),apply(X,"H"),i+1)
            continue
        P=p;Y=X;ext=[]
        for e in range(100):
            if any(t==P and V<=Y for t,V in ext[1:]):break
            ext.append((P,Y))
            if e or i in (0,length-2):
                put(sig(P,'S'),apply(Y,'S'),i+1)
            op='E' if P.bit_count()%2 else 'X'
            Y=apply(Y,op); P=sig(P,op)
        else:assert False
    print("cases",len(cases),"stops",stops,"handoff",sum(map(len,bridge.values())),flush=True)
    for p,F in bridge.items():
        for X in F:propagate(p,[todo[x] for x in X])
for count in range(6):
    one()
    pre2=check()
    if {(p,frozenset(X)) for p,X in pre}=={(p,frozenset(X))for p,X in pre2}:break
    pre=pre2
else:assert False
