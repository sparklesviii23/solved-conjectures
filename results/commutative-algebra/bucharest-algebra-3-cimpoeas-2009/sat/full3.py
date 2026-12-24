# full3.py n d k step sol map out : layer-1 intervals (bracket rule, recomputed independently in Python)
# + remainder intervals from the SAT model (expanded under rotation by multiples of step); writes "F G" lines.
import sys, itertools, os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','construct'))
from layer import Y
n,d,k,step=map(int,sys.argv[1:5]); q=k-d; full=(1<<n)-1
rot=lambda x,r: ((x<<r)|(x>>(n-r)))&full if r%n else x
bm=lambda s: sum(1<<i for i in s)
iv=set()
for F in itertools.combinations(range(n),d): iv.add((bm(F),bm(F)|bm(Y(n,F,q))))
tv=set()
for line in open(sys.argv[5]):
    if line.startswith('v'): tv.update(int(x) for x in line.split()[1:] if int(x)>0)
R=range(0,n,step) if step else [0]
for line in open(sys.argv[6]):
    v,A,B=map(int,line.split())
    if v in tv:
        for r in R: iv.add((rot(A,r),rot(B,r)))
with open(sys.argv[7],'w') as o:
    for F,G in sorted(iv,key=lambda p:(p[1],p[0])): o.write(f"{F} {G}\n")
print("intervals",len(iv))
