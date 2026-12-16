"""Q3.8 (arXiv 1103.1758): characterise companion functions s of CL-structures.
Test of the GF(2) criterion: after flipping vertices so that a spanning tree T is
unswitched and contracting T, one gets a one-vertex ribbon graph (chord word W, twists t);
#boundary components = 1 + corank_GF(2)(A), A = interlace matrix of W with diag t.
So s is the companion function of a strip  <=>  A is nonsingular over GF(2)."""
import random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ribbon import faces, random_graph, random_rot
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 7)

def rank2(rows):
    rows=[r for r in rows]; rk=0; ncol=len(rows)
    rows=[int(''.join(map(str,r)),2) if r else 0 for r in rows]
    for bit in reversed(range(ncol)):
        piv=next((i for i in range(rk,len(rows)) if rows[i]>>bit&1),None)
        if piv is None: continue
        rows[rk],rows[piv]=rows[piv],rows[rk]
        for i in range(len(rows)):
            if i!=rk and rows[i]>>bit&1: rows[i]^=rows[rk]
        rk+=1
    return rk

def bouquet(nv,edges,rot,s):
    rot=[list(r) for r in rot]; s=list(s)
    adj=[[] for _ in range(nv)]
    for e,(u,v) in enumerate(edges):
        if u!=v: adj[u].append((v,e)); adj[v].append((u,e))
    par={0:None}; order=[0]; tree=set()
    for x in order:
        for y,e in adj[x]:
            if y not in par: par[y]=(x,e); order.append(y); tree.add(e)
    # flip parity
    flip={0:0}
    for x in order[1:]:
        p,e=par[x]; flip[x]=flip[p]^s[e]
    for v in range(nv):
        if flip[v]:
            rot[v]=rot[v][::-1]
            for e,(a,b) in enumerate(edges):
                if a==v and b!=v: s[e]^=1
                elif b==v and a!=v: s[e]^=1
    for e in tree: assert s[e]==0
    # contract tree edges (children into parents, deepest first)
    for x in reversed(order[1:]):
        p,e=par[x]
        dx=(e,0) if edges[e][0]==x else (e,1)
        dp=(e,1-dx[1])
        i=rot[x].index(dx); seq=rot[x][i+1:]+rot[x][:i]
        j=rot[p].index(dp); rot[p]=rot[p][:j]+seq+rot[p][j+1:]
        rot[x]=[]
    word=[d[0] for d in rot[0]]
    nt=[e for e in range(len(edges)) if e not in tree]
    return word,nt,s,rot[0]

def interlace_rank_faces(word,nt,s):
    pos={}
    for i,e in enumerate(word): pos.setdefault(e,[]).append(i)
    k=len(nt); A=[[0]*k for _ in range(k)]
    for a in range(k):
        A[a][a]=s[nt[a]]
        for b in range(k):
            if a!=b:
                i1,i2=pos[nt[a]]; j1,j2=pos[nt[b]]
                A[a][b]= 1 if (i1<j1<i2)!=(i1<j2<i2) else 0
    if k==0: return 1
    return 1+(k-rank2(A))

bad=0; tot=0; strips=0
for trial in range(3000):
    nv=random.randint(1,7)
    edges=random_graph(nv,random.choice([(3,),(3,4),(2,3,4,5)]))
    if len(edges)>14: continue
    rot=random_rot(nv,edges)
    for _ in range(5):
        s=[random.randint(0,1) for _ in edges]
        f=faces(nv,edges,rot,s)
        word,nt,s2,r0=bouquet(nv,edges,rot,s)
        # face count of the contracted bouquet by tracing, and by the rank formula
        bed=[(0,0)]*len(nt); idx={e:i for i,e in enumerate(nt)}
        seen={}; brot=[]
        for e in word:
            end=seen.get(e,0); seen[e]=1; brot.append((idx[e],end))
        fb=faces(1,bed,[brot],[s2[e] for e in nt])
        fr=interlace_rank_faces(word,nt,s2)
        tot+=1; strips+=(f==1)
        if not (f==fb==fr): bad+=1; print("MISMATCH",edges,s,f,fb,fr)
print("instances:",tot,"strips among them:",strips,"mismatches (trace vs contracted trace vs rank formula):",bad)
