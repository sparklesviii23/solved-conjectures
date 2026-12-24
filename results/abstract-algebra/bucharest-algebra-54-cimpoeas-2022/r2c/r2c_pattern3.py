# Usage: python -I r2c_pattern2.py < stream   (G/D/V stream from r2c_emit.g)
# Exact search for the two relation families of search_r2.md among the atoms of degree-smallest monomial
# characters (first NMON in degree order; atomicity of s only involves monomial characters of smaller degree):
#  COMPANION: non-monomial chi, distinct atoms a != c with <a,chi> = <c,chi> = 1 and a-chi, c-chi in M(G);
#             binomial  a + (c-chi) = c + (a-chi)  (Lemma 4 of search_r2.md).
#  SIMPLEX(k): atom S = chi_1+...+chi_k (distinct irreducibles), every S-chi_j an atom; (k-1)S = sum_j (S-chi_j).
# Each group gets at most TCAP seconds (then "TIMEOUT" with what was found so far). All tests are exact.
import sys,ast,signal
NMON=100000; TCAP=90
le=lambda a,b: all(x<=y for x,y in zip(a,b))
class TO(Exception): pass
def handler(s,f): raise TO
signal.signal(signal.SIGALRM,handler)
def process(nm,degs,V):
    r=len(degs); deg=lambda v: sum(a*b for a,b in zip(v,degs))
    allm=sorted({tuple(v) for v,h in V if any(v)},key=lambda m:(deg(m),m)); monset=set(allm)
    nonmon=[j for j in range(r) if tuple(1 if k==j else 0 for k in range(r)) not in monset]
    memo={}
    def inM(v):
        # exact: v is a sum of monomial characters (v = 0 allowed)
        if not any(v) or v in monset: return True
        if v in memo: return memo[v]
        dv=deg(v); res=False
        for u in allm:
            if deg(u)>=dv: break
            if le(u,v) and inM(tuple(y-x for x,y in zip(u,v))): res=True; break
        memo[v]=res; return res
    def nmv(v): return '+'.join((str(k) if k>1 else '')+'x%d(%d%s)'%(j+1,degs[j],'*' if j in nonmon else '') for j,k in enumerate(v) if k)
    found=[]; atoms=[]; status='done'
    signal.alarm(TCAP)
    try:
        for s in allm[:NMON]:
            ds=deg(s)
            if not any(le(u,s) and inM(tuple(y-x for x,y in zip(u,s))) for u in allm if deg(u)<ds): atoms.append(s)
        atomset=set(atoms)
        for S in atoms:
            sup=[j for j in range(r) if S[j]]
            if len(sup)>=2 and all(S[j]==1 for j in sup) and all(tuple(S[k]-(1 if k==j else 0) for k in range(r)) in atomset for j in sup):
                found.append('SIMPLEX(%d) S=%s'%(len(sup),nmv(S))); break
        for c in nonmon:
            e=tuple(1 if k==c else 0 for k in range(r)); good=[]
            for a in atoms:
                if a[c]==1 and inM(tuple(x-y for x,y in zip(a,e))):
                    good.append(a)
                    if len(good)==2: break
            if len(good)==2:
                found.append('COMPANION chi=x%d(%d): a=%s ; c=%s'%(c+1,degs[c],nmv(good[0]),nmv(good[1]))); break
    except TO: status='TIMEOUT'
    signal.alarm(0)
    print('P',nm,'r=',r,'nonmon=',len(nonmon),'atoms_scanned=',len(atoms),status,'|',' || '.join(found) if found else 'NONE',flush=True)
cur=None
for line in sys.stdin:
    line=line.rstrip('\n')
    if line.startswith('G '): cur=line[2:]
    elif line.startswith('D '): degs=ast.literal_eval(line[2:])
    elif line.startswith('V '): process(cur,degs,ast.literal_eval(line[2:]))
