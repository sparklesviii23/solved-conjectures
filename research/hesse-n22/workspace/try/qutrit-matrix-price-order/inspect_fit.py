"""Recompute finite LP margins and dual moments from the archived costs."""
import numpy as np
import ordered,terms,out,channels
def check(tag,model):
    d=np.load(tag+'.npz')
    R=d['rows'][d['idx']];A=d['cost'];z=d['z'];mu=d['weights']
    args=d['args'];nf=int(d['free'])
    F=[]
    for j in range(0,len(R),96):
        X=R[j:j+96]
        if model==0:G,f=channels.features(X,*args)
        if model==1:G,f=terms.features(X,*args)
        if model==2:G,f=out.aug(X,*args)
        if model==3:G,f=ordered.augment(X,args)
        assert f==nf
        F.append(np.einsum("tij,tj->ti",G,A[j:j+96]))
    F=np.vstack(F)
    assert np.min(z[nf:])>=-1.e-7 and np.max(abs(z))<=1.000001
    assert np.min(mu)>-1.e-7 and abs(mu.sum()-1.)<2.e-6
    m=mu@F
    upper=abs(m[:nf]).sum()+np.maximum(m[nf:],0.).sum()
    assert abs((F@z).min()-float(d['gap']))<1.e-6
    assert (F@z).min()<=upper+1.e-6
    C=A.reshape(-1,3,4)
    t=C[:,:,:2].sum(axis=2)
    assert np.max(abs(t.sum(axis=1)-1))<2.e-5
    e=np.linalg.norm(np.stack([C[:,:,0]-C[:,:,1],2*C[:,:,2],2*C[:,:,3]]),axis=0)
    assert (t-e).min()>-2.e-5
    if model==3:
        o=np.take_along_axis(t,np.argsort(R[:,8:11],axis=1),axis=1)
        assert np.diff(o,axis=1).min()>-2.e-5
    print(tag.split("/")[-1],"rows",len(A),"active",sum(mu>1.e-9),"gap",float(d['gap']),"box dual",upper)
    if model:
        J=(abs(R[:,5:8]-.5)>=.1-1.e-10).any(axis=1)
        print("  outlier mass",mu@J,"mean relative bias weighted by traces",mu@e.sum(axis=1))
if __name__=="__main__":
    check('../qutrit-matrix-game-six/first',0)
    for n in ('eqphysical','equnfiltered','weighted','adapt','square','deepen'):
        check('../qutrit-matrix-distinct-six/'+n,1)
    check('../qutrit-matrix-outliers/out',2)
    for n in ('asc','ordered'):check(n,3)
