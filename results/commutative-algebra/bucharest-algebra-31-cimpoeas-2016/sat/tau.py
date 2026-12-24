# tau.py m out [b] : exact local values for Lemma G' (block A of b new vertices, default b = m+1).
# Segment = r-run (s_1..s_r), A = a_0..a_m, u-run; complex B(Fs) = {Y subset seg : Y contains Fs, no m consecutive in seg}.
# tau(r,u,Fs) = max over interval partitions of B(Fs) of the least top size (absolute |top|), computed by SAT on the link
# with tops of size exactly k (Lemma T applies to the link, a simplicial complex).  Output lines: r u Fsmask tau f:g ... (a partition of the link realising tau; seg bit i = s_{i+1})
import sys, subprocess, os, tempfile
m=int(sys.argv[1]); b=int(sys.argv[3]) if len(sys.argv)>3 else m+1; CAD=os.path.expanduser('cadical')
def runfree(Y,n):
    a=Y
    for i in range(1,m): a&=Y>>i
    return a==0
def sdepth_ge(faces, k, ground):
    # faces: set of bitmasks (simplicial complex on 'ground' bits); tops exactly k among faces
    tops=[G for G in faces if bin(G).count('1')==k]
    need=[H for H in faces if bin(H).count('1')<=k]
    if not need: return [(H,H) for H in faces]
    gb=[i for i in range(32) if ground>>i&1]
    nv=0; cl=[]; cover={}
    for G in tops:
        gl=[i for i in gb if G>>i&1]; L=1<<k; b0=nv+1; x0=nv+1+k; nv+=k+L
        def dep(l): return sum(1<<gl[j] for j in range(k) if l>>j&1)
        for l in range(L):
            cover.setdefault(dep(l),[]).append(x0+l)
            if l==L-1: cl.append([x0+l]); continue
            w=max(j for j in range(k) if not l>>j&1); up=x0+(l|1<<w); bw=b0+w
            cl+= [[-(x0+l),up],[-(x0+l),-bw],[x0+l,-up,bw]]
    for H in need:
        l=cover.get(H,[])
        if not l: return None
        cl.append(l)
        for i in range(len(l)):
            for j in range(i+1,len(l)): cl.append([-l[i],-l[j]])
    fd,fn=tempfile.mkstemp(suffix='.cnf'); 
    with os.fdopen(fd,'w') as o:
        o.write(f"p cnf {nv} {len(cl)}\n"); o.write(''.join(' '.join(map(str,c))+' 0\n' for c in cl))
    r=subprocess.run([CAD,'-q',fn],capture_output=True,text=True); os.unlink(fn)
    if 's SATISFIABLE' not in r.stdout: return None
    val=set(int(t) for l in r.stdout.split('\n') if l.startswith('v ') for t in l.split()[1:] if int(t)>0)
    part=[]; cov=set(); base=1
    for G in tops:
        gl=[i for i in gb if G>>i&1]
        F=sum(1<<gl[j] for j in range(k) if base+j in val); base+=k+(1<<k); part.append((F,G))
        D=G&~F; t=D
        while True:
            cov.add(F|t)
            if t==0: break
            t=(t-1)&D
    part+=[(H,H) for H in faces if H not in cov]   # faces above k: singletons
    return part
out=open(sys.argv[2],'w')
for r in range(m):
    for u in range(m):
        S=r+b+u; full=(1<<S)-1
        runs=((1<<r)-1) | (((1<<u)-1)<<(r+b))
        Fs=runs
        while True:
            link=set(Y for Y in range(1<<S) if Y&Fs==0 and runfree(Y|Fs,S))
            gr=full&~Fs; best=0; bp=None
            for k in range(0,S-bin(Fs).count('1')+1):
                p=sdepth_ge(link,k,gr)
                if p is not None: best=k; bp=p
                else: break
            out.write(f"{r} {u} {Fs} {best+bin(Fs).count('1')} "+' '.join(f"{f}:{g}" for f,g in bp)+"\n"); out.flush()
            if Fs==0: break
            Fs=(Fs-1)&runs
