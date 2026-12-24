# decsym.py n map solverlog out : decode gensym output (reflection-invariant partition)
import sys
n=int(sys.argv[1]); sg=lambda x: sum(1<<((n-i)%n) for i in range(n) if x>>i&1)
val=set(); sat=None
for l in open(sys.argv[3]):
    if l.startswith('s '): sat=l.strip()
    if l.startswith('v '): val.update(int(t) for t in l.split()[1:] if int(t)>0)
assert sat=='s SATISFIABLE', sat
with open(sys.argv[4],'w') as o:
    for l in open(sys.argv[2]):
        G,base,R=map(int,l.split()); b=[i for i in range(32) if R>>i&1]
        F=sum(1<<b[j] for j in range(len(b)) if base+j in val)
        if G!=R: F=sg(F)
        o.write(f"{F} {G}\n")
