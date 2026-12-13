from design import train,fit
from terms import *
import design
def family(A,wt,seed,geom):
    R=np.array(A);R=R[R[:,4]==0]
    extra=0 if wt==0 else (9 if geom in ('all','middle') else 3)
    X=np.repeat(R,1+extra,axis=0)
    w=np.full((len(X),3),.5)
    if wt:
        rng=np.random.default_rng(seed)
        if geom in ('all','middle'):
            box=[.4,.6] if geom=='middle' else [.13,1.]
            w.reshape(-1,10,3)[:,1:9]=np.array(list(product(box,repeat=3)))
            w[9::10]=rng.uniform(.13,1.,size=(len(R),3))
        else:
            w.reshape(-1,4,3)[:,1:]=rng.uniform(.13,1.,size=(len(R),3,3))
    r,_=build(X)
    if geom not in ('all','middle','unfiltered'):
        pc=np.einsum('tni,tnj,tn->tij',r,r.conj(),w)
        lim=np.linalg.eigvalsh(pc)[:,-1]
        if wt:
            use=(np.arange(len(w))%4>0)
            w[use]/=np.maximum(1,lim[use,None])
            lim[use]=np.minimum(1,lim[use])
        keep=(lim<=1.+1.e-7)&(w.min(axis=1)>=.1295)
        X=X[keep];w=w[keep]
    return np.hstack([X,w])
def run(tag,v,N,n,hn,lev,wt,batch,count,seed,geom,reg=1.e-5):
    design.special=lambda t:family(list(special(17)),wt,seed,geom)
    design.generate=lambda b,t:family(list(generate(b,t)),wt,t+527,geom)
    design.features=features
    return train(tag,v,N,n,hn,lev,wt,batch,count,seed,reg)
if __name__=="__main__":run(sys.argv[1],float(sys.argv[2]),*map(int,sys.argv[3:11]),sys.argv[11],*map(float,sys.argv[12:]))
