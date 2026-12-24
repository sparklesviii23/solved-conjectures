# Usage: python -I r2c_saturation.py < stream   (G/D/V stream from r2c_emit.g)
# Saturation test (Lemma 2 of search_r2.md): if I_G = 0 then k*phi in M(G) implies phi in M(G).
# Reports non-monomial chi for which some multiple k*chi (k >= 2) is itself a monomial character Ind_H(lambda);
# each such chi certifies I_G != 0 (chi is not in M(G): chi is irreducible and not monomial).
import sys,ast
def process(nm,degs,V):
    r=len(degs); mons={tuple(v):h for v,h in V if any(v)}
    hits=[]
    for v,h in mons.items():
        sup=[j for j in range(r) if v[j]]
        if len(sup)==1 and v[sup[0]]>=2:
            j=sup[0]; e=tuple(1 if k==j else 0 for k in range(r))
            if e not in mons: hits.append('%d*x%d(%d) = Ind from |H|=%d'%(v[j],j+1,degs[j],h))
    print('S',nm,'|',' ; '.join(sorted(hits)) if hits else 'none',flush=True)
cur=None
for line in sys.stdin:
    line=line.rstrip('\n')
    if line.startswith('G '): cur=line[2:]
    elif line.startswith('D '): degs=ast.literal_eval(line[2:])
    elif line.startswith('V '): process(cur,degs,ast.literal_eval(line[2:]))
