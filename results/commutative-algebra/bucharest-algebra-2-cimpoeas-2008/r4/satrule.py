# SAT test: tops G (|G|=w+1, G in S), interval I(G,m) = {G\Y : Y subset T(G,m)}, T = {g} U leftends(R(G,m))
# R chosen by RULE. Variables: choice of m(G). Check exactly-once cover of S-members of size <= w.
import sys, itertools, subprocess, os
d=int(sys.argv[1]); RULE=sys.argv[2]; FULLP = len(sys.argv)>3 and sys.argv[3]=='full'
w=d-1; n=2*w+1
def inS(m):
    if m==0: return False
    if FULLP: return True
    c=[(m>>i)&1 for i in range(n)]
    run=0
    for i in range(2*n):
        if c[i%n]: run=0
        else:
            run+=1
            if run>=w: return False
    return True
def forest(G):
    # returns g, list of nodes: (left,right,parent,depth) in preorder, positions clockwise from g
    el=[(G>>i)&1 for i in range(n)]
    # find g: unique start where prefix sums stay positive
    for g in range(n):
        if not el[g]: continue
        s=0; ok=True
        for t in range(n):
            s+= 1 if el[(g+t)%n] else -1
            if s<=0: ok=False;break
        if ok: break
    nodes=[]; stack=[]
    for t in range(1,n):
        p=(g+t)%n
        if el[p]:
            nodes.append([p,None,stack[-1] if stack else -1,len(stack),t]); stack.append(len(nodes)-1)
        else:
            k=stack.pop(); nodes[k][1]=p; nodes[k].append(t)
    return g,nodes
def chooseR(nodes,m):
    idx=list(range(len(nodes)))
    if RULE=='pre': order=idx
    elif RULE=='post': order=sorted(idx,key=lambda k:-nodes[k][5])  # right end latest first
    elif RULE=='bfs': order=sorted(idx,key=lambda k:(nodes[k][3],nodes[k][4]))
    elif RULE=='bfsr': order=sorted(idx,key=lambda k:(nodes[k][3],-nodes[k][4]))
    elif RULE=='prer': # preorder but children right-to-left
        ch={}
        for k in idx: ch.setdefault(nodes[k][2],[]).append(k)
        order=[]
        def dfs(k):
            order.append(k)
            for c in reversed(ch.get(k,[])): dfs(c)
        for c in reversed(ch.get(-1,[])): dfs(c)
    return [nodes[k][0] for k in order[:m]]
tops=[G for G in range(1<<n) if bin(G).count('1')==w+1 and inS(G)]
var={}; nv=0; clauses=[]
cover={}
for G in tops:
    g,nodes=forest(G)
    vs=[]
    for m in range(-1,w-2):
        if m==-1: T=[]
        else: T=[g]+chooseR(nodes,m)
        Tm=sum(1<<t for t in T)
        A=G & ~Tm
        if m>=0 and not inS(A): continue
        if bin(A).count('1')<1: continue
        nv+=1; var[(G,m)]=nv; vs.append(nv)
        sub=Tm
        while True:
            B=G & ~sub
            if bin(B).count('1')<=w: cover.setdefault(B,[]).append(nv)
            if sub==0: break
            sub=(sub-1)&Tm
    clauses.append(vs)
    for a,b in itertools.combinations(vs,2): clauses.append([-a,-b])
cnt=0
for B in range(1<<n):
    k=bin(B).count('1')
    if 1<=k<=w and inS(B):
        L=cover.get(B,[]); cnt+=1
        if not L: print("uncoverable",bin(B)); 
        clauses.append(L)
        for a,b in itertools.combinations(L,2): clauses.append([-a,-b])
fn=f"$TMPDIR"
with open(fn,'w') as f:
    f.write(f"p cnf {nv} {len(clauses)}\n")
    for c in clauses: f.write(" ".join(map(str,c))+" 0\n")
res=subprocess.run([os.path.expanduser("cadical"),"-q",fn],capture_output=True,text=True)
st=[l for l in res.stdout.split("\n") if l.startswith("s ")]
print(d,RULE,"full" if FULLP else "S","vars",nv,"sets",cnt,st)
if 'SATISFIABLE' in st[0] and 'UN' not in st[0]:
    val=set()
    for l in res.stdout.split("\n"):
        if l.startswith("v "): val|={int(x) for x in l[2:].split() if int(x)>0}
    import pickle
    sol={G:m for (G,m),v in var.items() if v in val}
    pickle.dump(sol,open(fn+".sol","wb"))
os.remove(fn)
