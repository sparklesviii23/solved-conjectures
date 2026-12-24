# Usage: python -I r2c_comp2.py < stream   (G/D/V stream from r2c_emit.g)
# Companion test (Lemma 3 of search_r2.md). For a non-monomial chi let
#   C(chi) = {alpha in M(G): chi not in supp(alpha), chi+alpha in M(G)}.
# If I_G = 0 there is gamma with chi+gamma an atom of M(G) and alpha-gamma in M(G)+{0} for every alpha in C(chi).
# Finite version used here: alpha = psi - chi for the 80 smallest monomial characters psi with <psi,chi> = 1,
# kept if alpha is (provably) in M(G). Membership tests use a depth-first search with a node budget; an
# exhausted budget counts as "unknown": unknown alphas are dropped, unknown alpha-gamma counts as "in M(G)",
# so every reported chi is a rigorous certificate of I_G != 0.
import sys,ast
le=lambda a,b: all(x<=y for x,y in zip(a,b))
class Budget(Exception): pass
def process(nm,degs,V):
    r=len(degs); deg=lambda v: sum(a*b for a,b in zip(v,degs))
    mons=sorted({tuple(v) for v,h in V if any(v)},key=lambda m:(deg(m),m)); monset=set(mons)
    memo={}
    def inM(v,budget=[0]):
        # True/False; raises Budget when the search is too large
        if not any(v): return True
        if v in monset: return True
        if v in memo: return memo[v]
        budget[0]+=1
        if budget[0]>20000: raise Budget
        res=False
        for u in mons:
            if deg(u)>deg(v): break
            if le(u,v) and inM(tuple(b-a for a,b in zip(u,v)),budget): res=True; break
        memo[v]=res; return res
    def test(v):
        try: return inM(v,[0])
        except Budget: return None
    def isatom(v):
        # v monomial; atom iff v is not a sum of two nonzero elements of M(G)
        for u in mons:
            if deg(u)>=deg(v): break
            if le(u,v):
                w=tuple(b-a for a,b in zip(u,v)); t=test(w)
                if t is None or t: return t is None and None
        return True
    nonmon=[j for j in range(r) if tuple(1 if k==j else 0 for k in range(r)) not in monset]
    hits=[]
    for c in nonmon:
        e=tuple(1 if k==c else 0 for k in range(r))
        S=[m for m in mons if m[c]==1][:80]
        C=[]
        for m in S:
            a=tuple(x-y for x,y in zip(m,e))
            if test(a) is True: C.append(a)
        if len(C)<2: continue
        mn=tuple(min(a[k] for a in C) for k in range(r))
        cands=[m for m in mons if m[c]==1 and le(tuple(x-y for x,y in zip(m,e)),mn)]
        cands=[m for m in cands if isatom(m) is not False]
        ok=[]
        for g in cands:
            gam=tuple(x-y for x,y in zip(g,e))
            if all(test(tuple(x-y for x,y in zip(a,gam))) is not False for a in C): ok.append(g)
        if not ok:
            # witness: two alphas already excluding all candidates, if a pair suffices
            wit=None
            for i1 in range(len(C)):
                for i2 in range(i1+1,len(C)):
                    pair=[C[i1],C[i2]]
                    mn2=tuple(min(a[k] for a in pair) for k in range(r))
                    c2=[m for m in mons if m[c]==1 and le(tuple(x-y for x,y in zip(m,e)),mn2) and isatom(m) is not False]
                    if all(any(test(tuple(x-y+z for x,y,z in zip(a,g,e))) is False for a in pair) for g in c2):
                        wit=(i1,i2); break
                if wit: break
            hits.append((c,wit,C))
    def nmv(v): return '+'.join((str(k) if k>1 else '')+'x%d(%d)'%(j+1,degs[j]) for j,k in enumerate(v) if k) or '0'
    out=[]
    for c,wit,C in hits:
        s='x%d(%d)'%(c+1,degs[c])
        if wit: s+='{a1=%s; a2=%s}'%(nmv(C[wit[0]]),nmv(C[wit[1]]))
        out.append(s)
    print('K',nm,'r=',r,'nonmon=',len(nonmon),'certified:',len(hits),' '.join(out) if out else 'none',flush=True)
cur=None
for line in sys.stdin:
    line=line.rstrip('\n')
    if line.startswith('G '): cur=line[2:]
    elif line.startswith('D '): degs=ast.literal_eval(line[2:])
    elif line.startswith('V '): process(cur,degs,ast.literal_eval(line[2:]))
