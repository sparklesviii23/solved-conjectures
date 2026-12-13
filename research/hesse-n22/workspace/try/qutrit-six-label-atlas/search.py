"""Reconstruct the archived search inputs and find witnesses. This is floating point work."""
from round_effects import *
import runpy
check=runpy.run_path(str(src.parent/"qutrit-six-label-corpus"/"verify.py"))
integer,collect,radius=(check[n] for n in ("integer","collect","radius"))
import csv,os,struct
from collections import Counter
import round_effects
from pathlib import Path
folder=Path(__file__).resolve().parent
def solve(item):
    j,V=item;k=min(6,len(V))
    ncall=0
    q=list(map(integer,struct.iter_unpack('<6d',np.asarray(V,dtype='<c16').tobytes())))
    for g in score(V,k):
        ncall+=1
        val,t,c,z,res=many(V[g],v=vH)
        if val>=0. or not np.isfinite(z).all():continue
        for threshold in (1.e-7,1.e-9):
            B,T=round_blocks(z,len(g),threshold)
            F=collect(k,B,T)
            try:
                r=min(radius(q[i],M)for i,M in zip(g,F))
            except AssertionError:continue
            if r>100:
                return [j,g.tolist(),B,T,r,ncall]
    return [j,[],[],[],0,ncall]
def main():
    old=os.getcwd()
    os.chdir(src)
    import data
    os.chdir(old)
    a=np.load(src/"corpus.npz")
    old=set(a["frame_id"])
    names=[s for s in data.rows if s not in old]
    assert len(names)==9760
    frames=[data.frame(i)for i in names]
    err=np.array([data.check(i,*f)for i,f in zip(names,frames)])
    print("geometric alignment errors",err.max(0),flush=True)
    print("frame sizes",Counter(len(f[0])for f in frames),flush=True)
    with gzip.GzipFile("directions.bin.gz",mode="wb",mtime=0)as out:
        for i,(V,w)in zip(names,frames):
            out.write(struct.pack("<12sB",i.encode("ascii"),len(V)))
            out.write(np.asarray(V,dtype="<c16").tobytes())
    ncall=weak=0;least=10**10
    counts=Counter()
    t0=time.perf_counter()
    with ProcessPoolExecutor(max_workers=5)as ex,gzip.GzipFile("field.jsonl.gz",mode="wb",mtime=0)as out:
        jobs=((j,F[0])for j,F in enumerate(frames))
        for j,g,B,T,r,n0 in ex.map(solve,jobs,chunksize=8):
            ncall+=n0
            counts[n0]+=1
            if r==0:
                print("weak",j,names[j],flush=True);weak+=1
            else:
                least=min(r,least)
            out.write((json.dumps([j,g,B,T],separators=(',',':'))+"\n").encode("ascii"))
            if j%250==249:print("seen",j+1,"solves",ncall,"weak",weak,"least",least,"seconds",time.perf_counter()-t0,flush=True)
    print("solves",ncall,"weak",weak,"least",least,"seconds",time.perf_counter()-t0)
    print("distribution",sorted(counts.items()))
if __name__=="__main__":main()
