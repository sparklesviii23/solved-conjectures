# decglue.py map solverlog out : path partition from the genglue variables (tops with y_G true)
import sys
mp=[tuple(map(int,l.split())) for l in open(sys.argv[1])]
val=set(); sat=None
for l in open(sys.argv[2]):
    if l.startswith('s '): sat=l.strip()
    if l.startswith('v '): val.update(int(t) for t in l.split()[1:] if int(t)>0)
assert sat=='s SATISFIABLE', sat
with open(sys.argv[3],'w') as o:
    for G,base,k in mp:
        if base not in val: continue
        b=[i for i in range(32) if G>>i&1]
        F=sum(1<<b[j] for j in range(k) if base+1+j in val)
        o.write(f"{F} {G}\n")
