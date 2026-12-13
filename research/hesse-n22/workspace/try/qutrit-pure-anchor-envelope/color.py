"""Piecewise price constraints for true pair states. Search only."""
from test import *
import pair
def restrict(row,v):
    M,b,c=pair.original(row,v)
    ex=np.stack([L for t,(a,f) in zip([traces[1],traces[2]],[L1,L2]) for L in (t-a*D[0],f*D[0]-t)])
    return sp.vstack([M,-sp.csc_matrix(ex)],format='csc'),np.r_[b,np.zeros(len(ex))],c+[cl.NonnegativeConeT(len(ex))]
pair.original=pair.program
pair.program=restrict
def feat(row,k,l,n,nc):
    _,_,e,w=frame(*row)
    out=np.zeros((nc,n,14,9))
    for i,c0 in enumerate([k,l]):
        j=1-i
        x,y=row[i],row[j]
        r=np.vdot(w[i],w[j]);f=np.vdot(e[i],w[j])
        p=1+4*i
        c=D[p+2]+1j*D[p+3]
        a=np.sqrt(y*(1-y))
        f0=np.array([y-1/3,a*r.real,(1-y)*(abs(r)**2-.5)])
        T=(np.array([D[0],D[p],D[p+1]])[:,None]*f0[:,None]).reshape(-1,19)
        T=np.vstack([T,a*(c*f).real,(1-y)*(c*f*r.conjugate()).real,
                     D[1+4*j]-mua*D[0],D[2+4*j]-mub*D[0],(D[1+4*j]+D[2+4*j])*(y-mux)])
        out[c0]+=np.einsum('a,bj->abj',basis(x,n),T)[:,:,:9]
    return out.reshape(-1,9)
def prepare(r,k,l,n=2):
    Q=feat(r,k,l,n,len(bands))
    B=harmonics(r,5,2)
    H=harmonics(r,5,1)
    mult=np.array([[int(k==i) for i in range(len(bands))],[int(l==i) for i in range(len(bands))]])
    profiles=np.vstack([np.eye(len(bands)),np.arange(len(bands))-(len(bands)-1)/2])
    u,v=mult@profiles.T
    return np.vstack([Q,np.outer(np.r_[B,np.kron(u*v,H)],D[0,:9])])
def pool(rows,n):
    global L1,L2
    for k,L1 in enumerate(bands):
        for l,L2 in enumerate(bands):
            for j,r in enumerate(rows):
                if r[0]==r[1] and k>l:continue
                O=Oracle(r)
                x=O.extreme(np.zeros(9))
                if x is None:continue
                M=prepare(r,k,l,n)
                yield (j,k,l),x,M,O
def start(rows,n,tag,iters):
    t=time.perf_counter()
    cache=[];ix=[];xs=[];cuts=[]
    for i,x,L,O in pool(rows,n):
        cache.append((i,L,O));ix.append(i);xs.append(x);cuts.append(L@x)
    free=n*14*len(bands)
    print("ready",len(cache),free,len(cuts[0]),time.perf_counter()-t,flush=True)
    for it in range(iters):
        z,gap,weights=fit(np.array(cuts),free)
        np.savez(tag+".npz",z=z,gap=gap,weights=weights,idx=ix,X=xs,G=rows)
        if gap<1.e-7:
            print("miss",it,gap,flush=True);return
        vals=[]
        for i,L,O in cache:
            obj=z@L
            x=O.extreme(obj)
            if x is None:continue
            val=obj@x
            vals.append(val)
            if val<gap-1.e-7:
                ix.append(i);xs.append(x);cuts.append(L@x)
        print(it,'margin',round(gap,9),'observed min',round(min(vals),9),'cuts',len(cuts),'time',time.perf_counter()-t,flush=True)
        if min(vals)>max(1.e-7,gap*.25):break
if __name__=="__main__":
    mua,mub,mux,mi,ma,threshold=map(float,sys.argv[1:7])
    bands=[(mi,threshold),(threshold,ma)]
    rows=np.vstack([list(lattice(6,4)),geometry(int(sys.argv[7]))])
    start(rows,int(sys.argv[8]),sys.argv[9],15)
