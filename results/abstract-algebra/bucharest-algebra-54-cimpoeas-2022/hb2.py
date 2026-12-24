# Replay: python3 -I hb2.py mon2.txt -- lower bound for Hilbert basis size p of M(G) vs r=#Irr(G).
# Monomial characters with no smaller nonzero monomial character below them are atoms, hence in the Hilbert basis.
# If #minimal > r then p > r. Groups with #minimal <= r are flagged for the full check of hb.py.
import re,sys,ast
txt=open(sys.argv[1]).read().replace('\\\n','')
recs=re.findall(r'(\d+) (\d+) (\[.*?\] \])',txt.replace('\n',' '),re.S)
flag=[]
for n,i,L in recs:
    mons=[tuple(v) for v in ast.literal_eval(L.replace(' ',''))]
    r=len(mons[0]); mons=[m for m in set(mons) if any(m)]
    mins=[s for s in mons if not any(t!=s and all(a<=b for a,b in zip(t,s)) for t in mons)]
    if len(mins)<=r: flag.append((n,i,len(mins),r))
    print(n,i,'r=',r,'minimal>=',len(mins),flush=True)
print('groups needing full check:',flag)
