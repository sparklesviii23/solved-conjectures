# Proposition 3.6 test of proof_r2.md: if M(G) is free, the projection P of M(G) onto the
# non-monomial coordinates S is a free monoid with exactly s=|S| atoms (and unimodular basis).
# Input: file written by r2p_216.g (line 1: degrees of S, line 2: list of S-parts of all monomial characters).
# Replay: python -I r2p_p12.py r2p_216.txt
import sys,ast
from functools import lru_cache
lines=open(sys.argv[1]).read().split('\n')
s=len(ast.literal_eval(lines[0])); vecs=sorted({tuple(v) for v in ast.literal_eval(lines[1]) if any(v)},key=lambda v:(sum(v),v))
le=lambda a,b: all(x<=y for x,y in zip(a,b))
@lru_cache(None)
def inP(v):
    if not any(v): return True
    return any(le(u,v) and inP(tuple(b-a for a,b in zip(u,v))) for u in vecs)
atoms=[v for v in vecs if not any(u!=v and le(u,v) and any(tuple(b-a for a,b in zip(u,v))) and inP(tuple(b-a for a,b in zip(u,v))) for u in vecs)]
print('s =',s,' atoms of P:',len(atoms),atoms)
print('NOT FREE (more atoms than s)' if len(atoms)>s else 'no contradiction from Proposition 3.6')
