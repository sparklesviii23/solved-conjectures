# Usage: python -I r2c_pattern.py < stream   (G/D/V stream from r2c_emit.g, e.g. gzip -dc r2c_prim_vecs.txt.gz)
# Searches two relation families among the atoms of M(G) built from the NMON smallest monomial characters
# (by degree; atomicity of a monomial character only depends on monomial characters of smaller degree, so the
# atoms found are exact):
#  COMPANION: non-monomial chi, distinct atoms a != c with <a,chi> = <c,chi> = 1 and a-chi, c-chi in M(G).
#             Relation a + (c-chi) = c + (a-chi): the chi-containing atom differs on the two sides.
#  SIMPLEX(k): atom S = chi_1+...+chi_k (distinct irreducibles) with every S-chi_j an atom:
#             (k-1)*S = sum_j (S-chi_j).
# Membership in M(G) is a depth-first search with a node budget; "unknown" never produces a certificate.
import sys,ast
NMON=600; BUDGET=4000
le=lambda a,b: all(x<=y for x,y in zip(a,b))
def process(nm,degs,V):
    r=len(degs); deg=lambda v: sum(a*b for a,b in zip(v,degs))
    allm=sorted({tuple(v) for v,h in V if any(v)},key=lambda m:(deg(m),m)); monset=set(allm)
    mons=allm[:NMON]
    nonmon=[j for j in range(r) if tuple(1 if k==j else 0 for k in range(r)) not in monset]
    memo={}
    def inM(v,b):
        if not any(v) or v in monset: return True
        if v in memo: return memo[v]
        b[0]+=1
        if b[0]>BUDGET: return None
        dv=deg(v); res=False; unk=False
        for u in reversed(allm):
            if deg(u)>=dv: continue
            if le(u,v):
                t=inM(tuple(y-x for x,y in zip(u,v)),b)
                if t: res=True; break
                if t is None: unk=True
        if not res and unk: return None
        memo[v]=res; return res
    def test(v): return inM(v,[0])
    atoms=[]
    for s in mons:
        ds=deg(s); dec=False; unk=False
        for u in allm:
            if deg(u)>=ds: break
            if le(u,s):
                t=test(tuple(y-x for x,y in zip(u,s)))
                if t: dec=True; break
                if t is None: unk=True
        if not dec and not unk: atoms.append(s)
    atomset=set(atoms); found=[]
    def nmv(v): return '+'.join((str(k) if k>1 else '')+'x%d(%d%s)'%(j+1,degs[j],'*' if j in nonmon else '') for j,k in enumerate(v) if k)
    for c in nonmon:
        e=tuple(1 if k==c else 0 for k in range(r))
        good=[a for a in atoms if a[c]==1 and test(tuple(x-y for x,y in zip(a,e))) is True]
        if len(good)>=2:
            found.append('COMPANION chi=x%d(%d): a=%s ; c=%s'%(c+1,degs[c],nmv(good[0]),nmv(good[1]))); break
    for S in atoms:
        sup=[j for j in range(r) if S[j]]
        if len(sup)>=2 and all(S[j]==1 for j in sup):
            if all(tuple(S[k]-(1 if k==j else 0) for k in range(r)) in atomset for j in sup):
                found.append('SIMPLEX(%d) S=%s'%(len(sup),nmv(S))); break
    print('P',nm,'r=',r,'nonmon=',len(nonmon),'atoms_scanned=',len(atoms),'|',' || '.join(found) if found else 'NONE',flush=True)
cur=None
for line in sys.stdin:
    line=line.rstrip('\n')
    if line.startswith('G '): cur=line[2:]
    elif line.startswith('D '): degs=ast.literal_eval(line[2:])
    elif line.startswith('V '): process(cur,degs,ast.literal_eval(line[2:]))
