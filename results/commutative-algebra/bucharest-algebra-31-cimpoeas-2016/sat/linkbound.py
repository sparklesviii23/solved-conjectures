# linkbound.py n m VMAX : link bound sdepth(D) <= |H| + sdepth(lk H) for faces H of D(n,m) (up to dihedral symmetry)
# whose link has at most VMAX vertices; reports faces with |H| + sdepth(lk H) < phi(n,m).
import sys, subprocess, os, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
n,m,VM=map(int,sys.argv[1:4]); full=(1<<n)-1
CAD=os.path.expanduser('cadical')
def phi(n,m): return n+1-(n+1)//(m+1)-(-(-(n+1)//(m+1)))
rot=lambda x,r: ((x<<r)|(x>>(n-r)))&full if r%n else x
def refl(x): return sum(1<<((n-i)%n) for i in range(n) if x>>i&1)
def face(x):
    a=x
    for i in range(1,m): a&=rot(x,i)
    return a==0
def sd_ge(faces,k):
    # partition of complex 'faces' with tops exactly k (Lemma T); pairwise AMO is fine at this size
    tops=[G for G in faces if bin(G).count('1')==k]; need=[H for H in faces if bin(H).count('1')<=k]
    nv=0; cl=[]; cover={}
    for G in tops:
        gl=[i for i in range(n) if G>>i&1]; L=1<<k; b0=nv+1; x0=nv+1+k; nv+=k+L
        for l in range(L):
            H=sum(1<<gl[j] for j in range(k) if l>>j&1); cover.setdefault(H,[]).append(x0+l)
            if l==L-1: cl.append([x0+l]); continue
            w=max(j for j in range(k) if not l>>j&1); cl+=[[-(x0+l),x0+(l|1<<w)],[-(x0+l),-(b0+w)],[x0+l,-(x0+(l|1<<w)),b0+w]]
    for H in need:
        l=cover.get(H)
        if not l: return False
        cl.append(l); cl+=[[-l[i],-l[j]] for i in range(len(l)) for j in range(i+1,len(l))]
    fd,fn=tempfile.mkstemp(suffix='.cnf')
    with os.fdopen(fd,'w') as o: o.write(f"p cnf {nv} {len(cl)}\n"+''.join(' '.join(map(str,c))+' 0\n' for c in cl))
    r=subprocess.run([CAD,'-q',fn],capture_output=True,text=True); os.unlink(fn); return 's SATISFIABLE' in r.stdout
P=phi(n,m); seen=set(); hits=[]
for H in range(full+1):
    if not face(H) or bin(H).count('1')>=P: continue
    c=min(min(rot(H,r),rot(refl(H),r)) for r in range(n))
    if c in seen: continue
    seen.add(c)
    V=[v for v in range(n) if not H>>v&1 and face(H|1<<v)]
    if len(V)>VM: continue
    need=P-bin(H).count('1')
    if len(V)<need: hits.append((H,len(V),'vertices')); continue
    # link faces as subsets of V (bits in original positions)
    Vb=sum(1<<v for v in V); lk=[]; s=Vb
    while True:
        if face(H|s): lk.append(s)
        if s==0: break
        s=(s-1)&Vb
    if not sd_ge(lk,need): hits.append((H,len(V),'sat'))
print(f"n={n} m={m} phi={P} faces checked (orbits) with |lk vertices|<={VM}; violations: {len(hits)}")
for H,v,why in hits[:10]:
    print(' H=',[i+1 for i in range(n) if H>>i&1],'|H|=',bin(H).count('1'),'link vertices',v,why)
