from adaptive import *
import terms,adaptive,fresh
def outlier(R,cut=.1,mode=0):
    P,Q,C=variables(R)
    w=R[:,5:8]
    if mode==0:J=(abs(w-.5)>=cut-1.e-10).astype(float)
    if mode==1:J=(w>=.5+cut-1.e-10).astype(float)
    if mode==2:J=(w<=.5-cut+1.e-10).astype(float)
    yield scalar(.4-J.max(axis=1,keepdims=True)+np.zeros_like(J))
    # For sampling without replacement: condition on the marked cost slot,
    # then its other two slots are a sample of size two out of five.
    T=np.roll(J,1,1);U=np.roll(J,2,1)
    yield scalar((1-J)*(.4-np.maximum(T,U)))
    # Condition on an ordered pair of inliers.
    for delta in [0,.03,.075]:
        for prop in range(6):
            def term(L,K,N):
                x,v,B,_,_=L
                free=(1-J)*(1-N)*(.25-K)
                if delta>0:free*=((abs(w-.5)<=delta)&(abs(np.roll(w,1 if L is P else 2,1)-.5)<=delta))
                if prop==0:return scalar(free)
                if prop==1:return scalar(x*free)
                if prop==2:return scalar((1-x)*free)
                if prop==3:return col(free)*((1-x)[...,None,None]*E/2+B)
                if prop==4:return col(free)*((1-x)[...,None,None]*E/2-B)
                return scalar((3*x-1)**2*free)
            yield (term(P,U,T)+term(Q,T,U))/2
    # Conditional second moment lower bound for a uniform pair of other slots.
    # Given i, the mean of (u_j-.5)^2+(u_k-.5)^2 is 2/5*(B-1.5-(u_i-.5)^2).
    s=(w-.5)**2
    yield scalar(.012-s-2.5*(np.roll(s,1,1)+np.roll(s,2,1)))
def aug(R,*args):
    mode=int(args[-1])
    F,n=terms.features(R,*args[:-1])
    H=np.array(list(outlier(R,mode=mode)))
    L=np.stack([H[...,0,0].real,H[...,1,1].real,2*H[...,0,1].real,2*H[...,0,1].imag],axis=-1)
    return np.concatenate([F,L.reshape((len(L),len(R),12)).transpose(1,0,2)],axis=1),n
def start(src,dst,mode,count,seed):
    fresh.features=aug;adaptive.features=aug
    d=np.load(src+'.npz');args=d['args']
    if len(args)==5:args=np.r_[args,mode]
    out={k:d[k] for k in d.files}
    out['args']=args
    np.savez(dst+'-input.npz',**out)
    np.savez(dst+'-extra.npz',rows=np.empty((0,8)),cost=np.empty((0,12)),vals=np.empty(0))
    def sampler(batch,seed,wt,mode0):
        R=dataset(batch,seed,3,mode0)
        return R
    adaptive.dataset=sampler
    adaptive.adaptive(dst+'-input',dst+'-extra',dst,9,count,seed,'physical',.0000002)
if __name__=="__main__":start(*sys.argv[1:3],*map(int,sys.argv[3:]))
