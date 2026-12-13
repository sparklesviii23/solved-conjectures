from optimize import *
def starts(seed,n):
    rng=np.random.default_rng(seed)
    d=np.load(src/'richer.npz')
    ix=np.nonzero(d['weights']>1.e-10)[0]
    h=np.load(src/'freshq.npz')
    for r,c in zip(h['rows'][:15],h['cost'][:15]):
        M=np.einsum("i,ijk->jk",d["z"],augment(r[None],d['args'])[0][0])
        yield r,M@c
    for i in rng.permutation(ix):
        r=d['rows'][int(d['idx'][i])]
        M=np.einsum("i,ijk->jk",d["z"],augment(r[None],d['args'])[0][0])
        yield r,M@d['cost'][i]
    for i,r in enumerate(dataset(n,seed,3,'physical')):
        yield r,rng.normal(size=12) if i%3 else np.zeros(12)
def scan(seed,n,dst):
    low=1.e6;m=0;ok=0;rec=[];ts=time.perf_counter();F=loadfit()
    for r,y in starts(seed,n):
        b=init(r,y)
        if b is None:continue
        p=optimize(b,F);m+=1
        g=min(constraints(p.x)[0])
        score0=p.fun/40
        if g>=-2.e-8 and abs(p.x@st-1.)<2.e-8:
            ok+=1
            rec.append(np.r_[score0,g,p.x])
            if score0<low:
                low=score0
                print("low",m,low,"violation",g,"row",rays(p.x),"cost",p.x[7:19],flush=True)
        if m%20==0:
            print("attempts",m,"retained",ok,"min",low,"seconds",time.perf_counter()-ts,flush=True)
            np.savez(dst+'.npz',records=np.array(rec))
    print("finished",m,ok,low,"seconds",time.perf_counter()-ts)
    np.savez(dst+'.npz',records=np.array(rec))
if __name__=="__main__":scan(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
