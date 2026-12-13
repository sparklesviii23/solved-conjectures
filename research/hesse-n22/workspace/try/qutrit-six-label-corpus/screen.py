from six import *
from pathlib import Path
src=Path(__file__).resolve().parent.parent/'qutrit-interpolation-stress'
vH=(1+4*np.cos(np.pi/9))/6
def score(V,k=6):
    J=np.array(list(combinations(range(len(V)),k)))
    H=abs(V.conj()@V.T)**2
    A=H[J[:,:,None],J[:,None,:]]
    # Select subsets admitting a nearly isotropic weighting.
    z=np.linalg.solve(A+.075*np.eye(k),np.ones((len(A),k,1)))[:,:,0].clip(min=.06)
    z/=z.sum(axis=1,keepdims=True)
    b=np.einsum("ni,nij,nj->n",z,A,z)-1/3
    c=np.mean(A,axis=(1,2))-1/3
    S=b+.12*c
    return J[np.argsort(S)]
def run(V,v0,cutoff=-1.e-6,limit=84):
    J=score(V)
    low=np.inf;ans=[]
    for i,g in enumerate(J[:limit]):
        value,t,c,z,res=many(V[g],v=v0)
        if 'Solved' not in t or res>5.e-6:continue
        low=min(low,value)
        ans.append([value,res,i,*g])
        if value<cutoff:break
    return ans
def main():
    d=np.load(src/'corpus.npz')
    t0=time.perf_counter();W=[];bad=0;skips=0
    for i in np.where((d['n']>=6)&(d['n']<=9))[0]:
        n=d['n'][i]
        V=d['rays'][i,:n];a=d['weights'][i,:n]
        assert np.max(abs((col(a)*outer(V,V)).sum(axis=0)-I))<1.e-6
        T=run(V,vH)
        if not T:
            skips+=1
            print("skip",i,n,d['frame_id'][i],flush=True);continue
        y=min(t[0]for t in T)
        W.extend([[i,n,*t]for t in T])
        if y>=-1.e-6:
            bad+=1
            print("weak",i,n,d['frame_id'][i],y,len(T),flush=True)
        if i%50==0:print("seen",i,"solves",len(W),"seconds",time.perf_counter()-t0,flush=True)
    print("solves",len(W),"weak",bad,"skip",skips,"seconds",time.perf_counter()-t0)
    np.savez("six.npz",data=W)
if __name__=="__main__":main()
