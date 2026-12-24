# Replay: python3 -I hb.py mon.txt -- Hilbert basis size p of M(G) vs r = #Irr(G) for each group listed
import re,sys,ast
from functools import lru_cache
txt=open(sys.argv[1]).read().replace('\\\n','')
recs=re.findall(r'(\d+) (\d+) (\[.*?\] \])',txt.replace('\n',' '),re.S)
bad=[]
for n,i,L in recs:
    mons=[tuple(v) for v in ast.literal_eval(L.replace(' ',''))]
    r=len(mons[0]); mons=sorted(set(mons),key=sum)
    @lru_cache(None)
    def inM(v):
        if not any(v): return True
        return any(all(a<=b for a,b in zip(t,v)) and inM(tuple(b-a for a,b in zip(t,v))) for t in mons if any(t))
    hb=[s for s in mons if not any(t!=s and all(a<=b for a,b in zip(t,s)) and any(b-a for a,b in zip(t,s)) and inM(tuple(b-a for a,b in zip(t,s))) for t in mons)]
    if len(hb)<=r: bad.append((n,i,len(hb),r))
    print(n,i,'r=',r,'p=',len(hb))
print('non-monomial groups with p = r (counterexamples):',bad)
