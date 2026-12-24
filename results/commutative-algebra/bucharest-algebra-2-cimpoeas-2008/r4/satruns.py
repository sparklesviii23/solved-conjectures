# SAT: intervals [A,G], G\A = union over a in A of the lambda_a points just before a (within gap), sum lambda = w+1-|A|.
import sys, itertools, subprocess, os, pickle
d=int(sys.argv[1]); w=d-1; n=2*w+1
SCR="$TMPDIR"
def inS(m):
    if m==0: return False
    run=0
    for i in range(2*n):
        if (m>>(i%n))&1: run=0
        else:
            run+=1
            if run>=w: return False
    return True
def comps_bounded(k,caps):
    if not caps:
        if k==0: yield []
        return
    for x in range(0,min(k,caps[0])+1):
        for rest in comps_bounded(k-x,caps[1:]): yield [x]+rest
S=[B for B in range(1<<n) if inS(B) and bin(B).count('1')<=w]
Sset=set(S)
var=[]; cover={}; topuse={}
for A in S:
    el=[i for i in range(n) if (A>>i)&1]; a=len(el)
    gaps=[(el[i]-el[i-1])%n or n for i in range(a)]  # gap before el[i]
    caps=[g-1 for g in gaps]
    for lam in comps_bounded(w+1-a,caps):
        Tm=0
        for i,x in enumerate(lam):
            for t in range(1,x+1): Tm|=1<<((el[i]-t)%n)
        v=len(var)+1; var.append((A,Tm))
        G=A|Tm; topuse.setdefault(G,[]).append(v)
        sub=Tm
        while True:
            B=A|sub
            if bin(B).count('1')<=w: cover.setdefault(B,[]).append(v)
            if sub==0: break
            sub=(sub-1)&Tm
cl=[]
for B in S:
    L=cover.get(B,[])
    cl.append(L)
    for x,y in itertools.combinations(L,2): cl.append([-x,-y])
for G,L in topuse.items():
    for x,y in itertools.combinations(L,2): cl.append([-x,-y])
fn=f"{SCR}/runs_{d}.cnf"
with open(fn,'w') as f:
    f.write(f"p cnf {len(var)} {len(cl)}\n")
    for c in cl: f.write(" ".join(map(str,c))+" 0\n")
res=subprocess.run([os.path.expanduser("cadical"),"-q",fn],capture_output=True,text=True)
st=[l for l in res.stdout.split("\n") if l.startswith("s ")]
print(d,"vars",len(var),"clauses",len(cl),st)
if st and st[0]=='s SATISFIABLE':
    val=set()
    for l in res.stdout.split("\n"):
        if l.startswith("v "): val|={int(x) for x in l[2:].split() if int(x)>0}
    sol=[var[v-1] for v in val if v<=len(var)]
    pickle.dump(sol,open(f"{SCR}/runs_{d}.sol","wb"))
os.remove(fn)
