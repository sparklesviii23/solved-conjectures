from local import *
def starts(seed,n):
    rng=np.random.default_rng(seed)
    d=np.load(base/'qutrit-pure-symmetric-cone'/'sharpen.npz')
    ix=np.nonzero(d['weights']>1.e-10)[0]
    for i in rng.permutation(ix):
        r=d['rows'][int(d['idx'][i])]
        M=np.einsum("i,ijk->jk",coeffs,profile(r,5,6,2,1))
        x=d['X'][i]@st[4:13]
        yield r,M@x
    for i,r in enumerate(geometry(n,seed)):
        x,y,a,b=r
        if i%7==0:r[1]=0.
        if i%7==1:r[2:]=[1.,0.]
        if i%7==2:r[2:]=[0.,0.]
        if i%7==3:r[2:]/=np.linalg.norm(r[2:])
        if i%7==4:r[3]=0.
        yield r,rng.normal(size=9) if i%3 else np.zeros(9)
def hunt(seed,n,dst):
    low=1.e6;m=0;ok=0;rec=[];ts=time.perf_counter()
    for r,y in starts(seed,n):
        b=init(r,y)
        if b is None:continue
        p=optimize(b);m+=1
        g=min(constraints(p.x)[0])
        score=p.fun/100
        if g>=-2.e-8 and abs(p.x@st-1.)<2.e-8:
            ok+=1
            rec.append(np.r_[score,g,p.x])
            if score<low:
                low=score
                print("low",m,low,"violation",g,"row",rays(p.x),"cost",p.x[4:13],flush=True)
        if m%40==0:
            print("attempts",m,"retained",ok,"min",low,"seconds",time.perf_counter()-ts,flush=True)
            np.savez(dst+'.npz',records=np.array(rec))
    print("finished",m,ok,low,"seconds",time.perf_counter()-ts)
    np.savez(dst+'.npz',records=np.array(rec))
if __name__=="__main__":hunt(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
