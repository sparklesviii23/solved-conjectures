# extract.py OUT MAP PART: write chosen intervals "F G" (bitmasks, bit i = vertex i+1) from a SAT model
import sys
out,mp,part=sys.argv[1:4]
true=set()
for line in open(out):
    if line.startswith('v '):
        for t in line.split()[1:]:
            v=int(t)
            if v>0: true.add(v)
rows=[]
for line in open(mp):
    v,F,G=map(int,line.split())
    if v in true: rows.append((F,G))
rows.sort(key=lambda r:(bin(r[0]).count('1'),r[0],r[1]))
with open(part,'w') as o:
    for F,G in rows: o.write(f"{F} {G}\n")
print(len(rows),"intervals")
