"""Floating screen. Paired spectra per frame; projection, volume and determinant tests."""
from itertools import combinations
from pathlib import Path
import numpy as np,sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'qutrit-filtered-polar'))
from best import upper,v
rng=np.random.default_rng(2026121401)
def rand(*s):return rng.normal(size=s)+1j*rng.normal(size=s)
def normal(X):return X/np.linalg.norm(X,axis=-1,keepdims=True)
def unit():return np.linalg.qr(rand(3,3))[0]
def frame(n,kind):
    if kind=='complex':A=rand(n,3)
    if kind=='real':A=rand(n,3).real
    if kind=='skew':A=rand(n,3)*np.exp(rng.uniform(-2.5,2.5,(n,1)))
    if kind=='flag':
        A=rand(n,3); k=rng.integers(1,n-2)
        A[:k,:2]=0;A[k:,2]=0
        A+=10**rng.uniform(-4,-.5)*rand(n,3)
    if kind=='cluster':
        m=rng.integers(3,n);ix=np.arange(n)%m
        A=normal(rand(m,3))[ix]+10**rng.uniform(-3,-.25)*rand(n,3)
    if kind=='basis':
        A=np.eye(3)[np.arange(n)%3]+10**rng.uniform(-4,-.3)*rand(n,3)
    if kind=='sic':
        w=np.exp(2j*np.pi/3);t=rng.uniform(0,np.pi/3)
        A=np.stack([np.roll(np.array([0,1,-w**i*np.exp(1j*t)])/np.sqrt(2),k) for i in range(3)for k in range(3)])
        A=A[rng.choice(9,n,False)]+10**rng.uniform(-2.5,-.35)*rand(n,3)
    H=np.linalg.qr(A)[0]
    if rng.random()<.7:H=H@unit()
    p=(abs(H)**2).sum(1)/3
    return normal(H),p
def geometry(X,p):
    J=np.array(list(combinations(range(p.shape[1]),3)))
    H=X[:,J]
    D=abs(np.linalg.det(H))**2
    pr=27*D*p[:,J].prod(-1)
    Q=abs(X@X.conj().transpose(0,2,1))**2
    nu=np.einsum('bi,bij,bj->b',p,Q**2,p)-1/6
    z=(pr*D).sum(-1)
    O=abs(np.cross(H,np.roll(H,1,axis=2)))**2
    diag=(abs(H)**2).sum(-2)
    minor=O.sum(-2)
    assert np.abs(pr.sum(1)-1).max()<2.e-11
    assert (z-3/8-2.25*nu+9*np.sqrt(.3)*nu.clip(0)**1.5).min()>-2.e-11
    return J,nu,z,pr,D,diag,minor
def spectrum(t,r):
    s=np.array([1.,t,t*r]);s/=s.sum();R=upper(3*s).sum()/3
    return s,R
def indices(s,R,pr,D,diag,minor):
    h=1/s;h/=h.sum();b=(1-R)/(1-s@s)
    L=diag@s
    F=minor@(h*h)
    K=(1-h@h)*np.sqrt(R)
    g=(3-diag@h)/2-b*L
    A=g*g-F
    E=K*np.sqrt(L*D)-A
    N=K*K*L*D-A*A
    mean=lambda X:np.sum(pr*X,axis=-1)
    raw=mean(E);sq=mean(N);div=mean(N/L)
    best=np.max(np.where(D>1.e-16,E,-np.inf),axis=-1)
    area=((s[:2].sum()**2-2*(1-np.sqrt(8/9))*s[0]*s[1])-R)/(1-s@s)
    combined=np.maximum(raw,sq)
    return np.column_stack((raw,sq,div,combined,best,np.full(len(raw),area),np.maximum(area,combined),np.maximum(area,best)))
def main(k=200):
    kinds=['complex','real','skew','flag','cluster','basis','sic']
    specs=[(t,r,*spectrum(t,r)) for t in (1,.9,.7,.5,.3,.15,.06,.02,.005,.0002) for r in (.005,.05,.087,.13,.2,.35,.55,.75,.9,1.)]
    out=[];frames=[];f=0
    for n in range(7,10):
        for kind in kinds:
            X,p=map(np.stack,zip(*(frame(n,kind) for _ in range(k))))
            J,nu,z,pr,D,d,m=geometry(X,p)
            Y=np.stack([indices(s,R,pr,D,d,m) for t,r,s,R in specs])
            frames.append((X,p))
            for j in range(k):
                for a,(t,r,s,R) in enumerate(specs):
                    out.append([f,n,kinds.index(kind),nu[j],z[j],t,r,R,*Y[a,j]])
                f+=1
            print(n,kind,'nu',np.round([nu.min(),nu.max()],6),'min',np.round(Y.min((0,1)),7),flush=True)
    data=np.array(out)
    np.savez_compressed('raw.npz',data=data)
    rows=['plain','square','divide','two','best','plane','two_or_plane','best_or_plane']
    print('columns',rows,'frames',f,'spectra',len(specs),'pairs',len(data))
    with open('strata.csv','w') as stream:
        writer=csv.writer(stream);writer.writerow(['lo','hi','frames','cases']+['min_'+s for s in rows]+['fails_'+s for s in rows])
        bins=[0,.0001,.001,.005,.01,.02,.03,.04,.05,.075,.1,.125,.15,.167]
        for lo,hi in zip(bins,bins[1:]):
            Y=data[(data[:,3]>=lo)&(data[:,3]<hi)]
            if not len(Y):continue
            worst=Y[:,8:].min(0)
            fail=(Y[:,8:]< -1.e-8).sum(0)
            writer.writerow([lo,hi,len(np.unique(Y[:,0])),len(Y),*worst,*fail])
            print(lo,hi,'min',np.round(worst,6),'fails',fail)
    for i,name in enumerate(rows):
        if name=='plane':continue
        for cond,L in [('all',data),('large',data[data[:,3]>=.02])]:
            u=L[L[:,8+i].argmin()]
            j=int(u[0]);X,p=frames[j//k]
            print(name,cond,'frame',j,kinds[int(u[2])],'nu t r value',u[3],u[5],u[6],u[8+i])
            np.savez('worst_'+name+'_'+cond+'.npz',X=X[j%k],p=p[j%k],row=u)
if __name__=='__main__':main(*map(int,sys.argv[1:]))

