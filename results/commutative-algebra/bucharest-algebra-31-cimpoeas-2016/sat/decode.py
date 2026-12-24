# decode.py map solverlog out : writes "F G" lines from the b[G,v] variables
import sys
mp=[tuple(map(int,l.split())) for l in open(sys.argv[1])]
val=set()
sat=None
for l in open(sys.argv[2]):
    if l.startswith('s '): sat=l.strip()
    if l.startswith('v '):
        for t in l.split()[1:]:
            t=int(t)
            if t>0: val.add(t)
assert sat=='s SATISFIABLE', sat
with open(sys.argv[3],'w') as o:
    for G,base in mp:
        bits=[i for i in range(32) if G>>i&1]
        F=sum(1<<bits[j] for j in range(len(bits)) if base+j in val)
        o.write(f"{F} {G}\n")
