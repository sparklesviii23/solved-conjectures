#!/usr/bin/env python3
"""Small-prime terminal spectra, exact normal-play minimax with an allowed set.
No nonstandard modules. p=19 runs for longer than the smaller tests.
Run python3 -B dec14-gordon-spectrum03.py
"""
from functools import lru_cache
from itertools import combinations

def solve(p, allowed, record=False):
    A=(1<<p)-1
    @lru_cache(maxsize=700000)
    def win(D,Q,v):
        # True = Black can meet the terminal condition.
        # Ordinary board v, unused costs D, unvisited points Q.
        r=D.bit_count()
        legal=D&((Q>>v)|(Q<<(p-v)))    # candidate cost d iff d+v in Q
        if not legal: return r in allowed
        black=(r%2==1)
        if r<min(allowed,default=p+1): return False
        while legal:
            bit=legal&(-legal)
            d=bit.bit_length()-1
            q=(d+v)%p
            if win(D^bit,Q^(1<<q),q)==black: return black
            legal^=bit
        return not black
    # White's first nonzero move can be normalized to 1 by scaling.
    ans=win(A^3,A^3,1)
    if record: print(p,sorted(allowed),int(ans),win.cache_info().misses,flush=True)
    win.cache_clear()
    return ans

def main():
    for p,k in [(3,0),(5,0),(7,1),(11,1),(13,2),(17,2),(19,3)]:
        universe=frozenset(range(2,p//2+1,2))
        need=frozenset(range(2,2*k+1,2))
        assert need<=universe
        if k:
            assert solve(p,need,True)
            for m in sorted(need): assert not solve(p,universe-{m},True)
        else: assert not solve(p,universe,True)

if __name__=='__main__': main()
