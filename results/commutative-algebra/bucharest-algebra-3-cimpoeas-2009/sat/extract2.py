# extract2.py n groupfile sol map out : true f-vars -> all intervals of their orbits under the group (dedup)
import sys
n=int(sys.argv[1])
gens=[list(map(int,l.split())) for l in open(sys.argv[2]) if l.strip()]
idp=tuple(range(n)); grp={idp}; fr=[idp]
while fr:
    nf=[]
    for p in fr:
        for g in gens:
            q=tuple(g[p[i]] for i in range(n))
            if q not in grp: grp.add(q); nf.append(q)
    fr=nf
def ap(p,x): return sum(1<<p[i] for i in range(n) if x>>i&1)
tv=set()
for line in open(sys.argv[3]):
    if line.startswith('v'):
        tv.update(int(x) for x in line.split()[1:] if int(x)>0)
iv=set(); reps=[]
for line in open(sys.argv[4]):
    v,F,G=map(int,line.split())
    if v in tv:
        reps.append((F,G))
        for p in grp: iv.add((ap(p,F),ap(p,G)))
with open(sys.argv[5]+'.reps','w') as o:
    for F,G in reps: o.write(f"{F} {G}\n")
with open(sys.argv[5],'w') as o:
    for F,G in sorted(iv,key=lambda q:(q[1],q[0])): o.write(f"{F} {G}\n")
print("group order",len(grp),"intervals",len(iv))
