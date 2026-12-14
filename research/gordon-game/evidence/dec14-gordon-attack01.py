"""Small-constant stress replay for dec14-gordon-attack01.md.
Python 3.10+, stdlib. This tests the attack and cleanup, not the asymptotic
probability bound or Isbell's conjecture. If an attack menu is empty, switch
to safe cleanup immediately rather than treating that as a failed trajectory.
"""
from random import Random
from collections import Counter
from math import isqrt

def play(p, seat, mode, seed):
    assert p%2 and all(p%i for i in range(2, isqrt(p)+1))
    rng=Random(seed)
    M=(1<<p)-1
    def rot(a,k):
        k%=p
        return ((a<<k)&M)|(a>>(p-k))
    def pick(a):
        assert a
        r=rng.randrange(a.bit_count()); offset=0; w=p
        while w>32:
            w=(w+1)//2
            l=a&((1<<w)-1); j=l.bit_count()
            if r<j: a=l
            else: a>>=w; offset+=w; r-=j
        for _ in range(r): a &= a-1
        return offset+(a&-a).bit_length()-1
    # x signed current; Q negative of unvisited signed locations.
    # MinusD = -D.  z is the chosen target in original signed coordinates.
    x=0; D=Q=MinusD=M^1
    costs=[]; z=None; n=0; misses=0; attacked=0; delay=0
    budget=p//1000 if mode else 0
    while True:
        own=(n%2==seat)
        if z is None and own and n>=p//10:
            z=(-pick(Q))%p
            x=(x-z)%p; Q=rot(Q,z)
            assert (Q&1) and x
        menu=Q & rot(D,-x)
        if not menu:break
        safe=Q & ~MinusD & ~1
        O=D & Q
        if not own or z is None:
            q=pick(menu)
            if z is not None and budget:
                candidates=0
                if mode==1:
                    # Preserve all O exits, consume two distinct incoming slots.
                    # The cost d must be in -Q, but not Q.  q∈I\O.
                    # Direct iteration only on override turns.
                    if O.bit_count()<p//40 and n%5 in (0,1):
                        pool=menu & MinusD & ~D
                        for _ in range(10):
                            if not pool:break
                            v=pick(pool); d=(x+v)%p
                            if (Q>>(-d%p))&1 and not (Q>>d)&1 and v!=(-d%p):
                                candidates=1<<v; break
                            pool ^= 1<<v
                if mode==2 and not O:
                    # Defer A's direct hit once all exits are removed.
                    if (MinusD>>q)&1 and (x+2*q)%p:
                        candidates=menu & ~MinusD
                if candidates:
                    q=pick(candidates); budget-=1
        elif not O and menu&1:
            q=0
        else:
            options=safe & rot(O,-x)
            if options:
                q=pick(options); attacked+=1
            elif menu&safe:
                q=pick(menu&safe)
                if O:misses+=1
                else:delay+=1
            else:
                return "no-safe", n, attacked, misses, delay
            assert q and not ((MinusD>>q)&1)
        d=(x+q)%p
        assert (D>>d)&1 and (Q>>q)&1
        if z is not None and not own:assert q!=0
        costs.append(d); n+=1; x=(-q)%p
        D^=1<<d; MinusD^=1<<(-d%p); Q^=1<<q
        if z is not None and not q:assert not (D&Q)
    # Independently replay in the original conventional coordinates.
    X={0}; T={0}; v=0
    for d in costs:
        assert 0<d<p and d not in T
        T.add(d); v=(v+d)%p
        assert v not in X
        X.add(v)
    assert not any(d not in T and (v+d)%p not in X for d in range(1,p))
    goal=z is not None and (v+z)%p==0
    if goal:assert (n-1)%2==seat
    return ("goal" if goal else "other-win" if (n-1)%2==seat else "loss"), n, attacked, misses, delay

if __name__=="__main__":
    for p,rep in [(127,50),(509,50),(2039,24),(8191,6),(32749,2)]:
        for mode in ([0] if p<1000 else [0,1,2]):
            a=[play(p,s,mode,(p*101+i)*41+s*3+mode) for s in (0,1) for i in range(rep)]
            print(p,mode,len(a),dict(Counter(t[0] for t in a)),
                "max plies",max(t[1]for t in a),"max safe fallbacks",max(t[3]for t in a),
                "max delay",max(t[4]for t in a),flush=True)
