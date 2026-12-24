# extract.py n M sol map out : true f-vars -> intervals, expanded under the group <sigma> used by gen (M as in gen's sym
# argument: 0 none, 1 full n-cycle, M>=2 floor(n/M) M-cycles on consecutive blocks), dedup; writes "F G" bitmasks per line
import sys
n=int(sys.argv[1]); M=int(sys.argv[2])
if M==1: M=n
if M==0: M=1
c=n//M
img=[(i//M)*M+((i%M)+1)%M if i<c*M else i for i in range(n)]
def sig(x): return sum(1<<img[i] for i in range(n) if x>>i&1)
tv=set()
for line in open(sys.argv[3]):
    if line.startswith('v'):
        for x in line.split()[1:]:
            x=int(x)
            if x>0: tv.add(x)
iv=set()
for line in open(sys.argv[4]):
    v,F,G=map(int,line.split())
    if v in tv:
        for r in range(M):
            iv.add((F,G)); F,G=sig(F),sig(G)
with open(sys.argv[5],'w') as o:
    for F,G in sorted(iv,key=lambda p:(p[1],p[0])): o.write(f"{F} {G}\n")
print("intervals",len(iv))
