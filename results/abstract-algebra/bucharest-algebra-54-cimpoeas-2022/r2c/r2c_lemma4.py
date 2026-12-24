# Usage: python -I r2c_lemma4.py < stream   (G/D/V stream from r2c_emit.g)
# Full companion test (Lemma 4 of search_r2.md), exact. Atoms are computed from the NMON smallest monomial
# characters. For each non-monomial chi:
#   C_fin(chi) = { alpha = a + t - chi : a atom with <a,chi> = 1, t atom with <t,chi> = 0 or t = 0, alpha in M(G) }
#   (a subset of C(chi) = {alpha in M(G): <alpha,chi> = 0, chi+alpha in M(G)}).
# Lemma 4: if I_G = 0 there is an atom e = chi+gamma with alpha-gamma in M(G)+{0} for all alpha in C(chi);
# such e has <e,chi> = 1, it is one of the atoms (all monomial characters are scanned), and e = chi+alpha
# whenever chi+alpha is itself an atom (its only factorization).
# If no scanned atom e works, chi certifies I_G != 0. Printed with two alphas that already exclude every e.
import sys,ast,signal
NMON=100000; TCAP=120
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
        if not any(v) or v in monset: return True
        if min(v)<0: return False
        if v in memo: return memo[v]
        dv=deg(v); res=False
        for u in allm:
            if deg(u)>=dv: break
            if le(u,v) and inM(tuple(y-x for x,y in zip(u,v))): res=True; break
        memo[v]=res; return res
    def nmv(v): return '+'.join((str(k) if k>1 else '')+'x%d(%d%s)'%(j+1,degs[j],'*' if j in nonmon else '') for j,k in enumerate(v) if k) or '0'
    sub=lambda a,b: tuple(x-y for x,y in zip(a,b)); add=lambda a,b: tuple(x+y for x,y in zip(a,b))
    status='done'; hits=[]
    signal.alarm(TCAP)
    try:
        atoms=[]
        for s in allm[:NMON]:
            ds=deg(s)
            if not any(le(u,s) and inM(sub(s,u)) for u in allm if deg(u)<ds): atoms.append(s)
        for c in nonmon:
            e=tuple(1 if k==c else 0 for k in range(r))
            A1=[a for a in atoms if a[c]==1]; A0=[None]+[t for t in atoms if t[c]==0]
            C=set()
            for a in A1:
                for t in A0:
                    al=sub(a,e) if t is None else sub(add(a,t),e)
                    if inM(al): C.add(al)
            if not C: continue
            C=sorted(C,key=deg)
            # e must satisfy alpha-gamma in M(G)+{0}; when chi+alpha is itself an atom, e must equal it
            aset=set(atoms)
            ok=lambda g,al: inM(sub(al,sub(g,e))) and (add(al,e) not in aset or add(al,e)==g)
            cand=[g for g in A1 if all(ok(g,al) for al in C)]
            if cand: continue
            wit=None
            for i in range(len(C)):
                for j in range(i+1,len(C)):
                    if all(not ok(g,C[i]) or not ok(g,C[j]) for g in A1): wit=(C[i],C[j]); break
                if wit: break
            hits.append('chi=x%d(%d)'%(c+1,degs[c])+(' alpha1=%s alpha2=%s'%(nmv(wit[0]),nmv(wit[1])) if wit else ' (needs >2 alphas)'))
            break
    except TO: status='TIMEOUT'
    signal.alarm(0)
    print('L4',nm,'r=',r,'nonmon=',len(nonmon),status,'|',hits[0] if hits else 'NONE',flush=True)
cur=None
for line in sys.stdin:
    line=line.rstrip('\n')
    if line.startswith('G '): cur=line[2:]
    elif line.startswith('D '): degs=ast.literal_eval(line[2:])
    elif line.startswith('V '): process(cur,degs,ast.literal_eval(line[2:]))
