# remsat.py d q [sym]: tight case. Remainder R = sets of size >= d+2 not in any layer-1 interval [F, F u Y_F].
# Decide by SAT whether R (sizes <= k) splits into intervals [A,B] contained in R with |B| = k (truncated form).
# sym=1: only rotation-invariant partitions. Prints SAT/UNSAT; on SAT writes the full partition of P(n,d) (layer 1 +
# remainder) to rem_d{d}q{q}.txt and checks it with ../sat/check.py.
import sys, itertools, subprocess, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from layer import Y
d,q=int(sys.argv[1]),int(sys.argv[2]); sym=int(sys.argv[3]) if len(sys.argv)>3 else 1  # sym = rotation step s (group <rot by s>); 0 = none
n=d+q*(d+1); k=d+q; full=(1<<n)-1
bm=lambda s: sum(1<<i for i in s)
L1=[]
covered=set()
for F in itertools.combinations(range(n),d):
    y=Y(n,F,q); G=bm(F)|bm(y); Fm=bm(F)
    assert len(y)==q
    L1.append((Fm,G))
    s=G&~Fm
    t=s
    while True:
        covered.add(Fm|t)
        if t==0: break
        t=(t-1)&s
R=set(); 
for j in range(d,k+1):
    for S in itertools.combinations(range(n),j):
        m=bm(S)
        if m not in covered: R.add(m)
print("n",n,"d",d,"q",q,"k",k,"layer1 sets",len(covered),"remainder (sizes<=k)",len(R), "min size", min(bin(x).count('1') for x in R) if R else None)
rot=lambda x,r: ((x<<r)|(x>>(n-r)))&full if r%n else x
ROTS=list(range(0,n,sym)) if sym else [0]
canon=lambda x: min(rot(x,r) for r in ROTS)
Rk=[x for x in R if bin(x).count('1')==k]
# vars: (A,B) with B in R size k, A subset B, whole interval in R; orbit reps when sym
def subsets(s):
    t=s
    while True:
        yield t
        if t==0: break
        t=(t-1)&s
var={}; nv=0
cover={}  # canonical set -> list of vars (with multiplicity check)
for B in Rk:
    if canon(B)!=B: continue
    for A in subsets(B):
        if bin(A).count('1')<d or A not in R: continue
        inner=[A|t for t in subsets(B&~A)]
        if not all(x in R for x in inner): continue
        # invariance: if B has stabilizer, require A fixed by it
        if any(rot(B,r)==B and rot(A,r)!=A for r in ROTS[1:]): continue
        nv+=1; var[nv]=(A,B)
        # orbit members containing canonical C: for each x in inner, its canonical form; count members
        seen={}
        for x in inner:
            c=canon(x); seen.setdefault(c,set())
            # member index: rotation r with rot(x,r)=c ; member = rot(B,r)
            for r in ROTS:
                if rot(x,r)==c: seen[c].add((rot(A,r),rot(B,r)))
        for c,mem in seen.items():
            cover.setdefault(c,[]).append((nv,len(mem)))
cl=[]
reps=set(canon(x) for x in R)
for c in reps:
    l=cover.get(c,[])
    good=[v for v,m in l if m==1]
    for v,m in l:
        if m>1: cl.append([-v])
    cl.append(good)
    for i in range(len(good)):
        for j in range(i+1,len(good)): cl.append([-good[i],-good[j]])
S='$TMPDIR'
fn=f'{S}/rem.cnf'
with open(fn,'w') as o:
    o.write(f"p cnf {nv} {len(cl)}\n")
    for c in cl: o.write(' '.join(map(str,c))+' 0\n')
CAD=os.path.expanduser('cadical')
r=subprocess.run([CAD,'-q','-t','600',fn],capture_output=True,text=True)
os.remove(fn)
print("vars",nv,"clauses",len(cl),"rc",r.returncode)
if r.returncode==10:
    tv=set(int(x) for l in r.stdout.split('\n') if l.startswith('v') for x in l.split()[1:] if int(x)>0)
    iv=set()
    for v in tv:
        if v in var:
            A,B=var[v]
            for rr in ROTS: iv.add((rot(A,rr),rot(B,rr)))
    out=os.path.join(os.path.dirname(os.path.abspath(__file__)),f'rem_d{d}q{q}.txt')
    with open(out,'w') as o:
        for F,G in sorted(set(L1)|iv,key=lambda p:(p[1],p[0])): o.write(f"{F} {G}\n")
    chk=subprocess.run([sys.executable,'-I',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sat','check.py'),str(n),str(d),str(k),out],capture_output=True,text=True)
    print(chk.stdout.strip())
