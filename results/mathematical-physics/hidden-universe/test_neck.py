"""Theorem 1, step 1, for data without symmetry: smallest value of mu-|J| after the change, by finite differences."""
import numpy as np
rng=np.random.default_rng(3); I3=np.eye(3); LAM=1.0
def data(seed):
    q=np.random.default_rng(seed); a=q.normal(size=(3,3,3,3))*.12; a=(a+a.transpose(1,0,2,3))/2; a=(a+a.transpose(0,1,3,2))/2
    k0=q.normal(size=(3,3))*.35; k0=(k0+k0.T)/2; k1=q.normal(size=(3,3,3))*.25; k1=(k1+k1.transpose(1,0,2))/2; b=q.normal(size=(3,3,3))*.1; b=(b+b.transpose(1,0,2))/2
    g=lambda x:I3+np.einsum('ijkl,...k,...l',a,x,x)+np.einsum('ijk,...k',b,x**3)
    k=lambda x:(k0+1.6*I3)+np.einsum('ijk,...k',k1,x)
    return g,k
step=lambda z:np.where(z<=0,0,np.where(z>=1,1,(lambda y:1/(1+np.exp(np.clip(1/y-1/(1-y),-700,700))))(np.clip(z,1e-9,1-1e-9))))
def muJ(gf,kf,x,h):
    n=len(x); D=np.eye(3)
    g=gf(x); gp=[[gf(x+sg*h[:,None]*D[i]) for i in range(3)] for sg in (1,-1)]
    dg=np.stack([(gp[0][i]-gp[1][i])/(2*h)[:,None,None] for i in range(3)],1)               # dg[n,l,i,j]
    ddg=np.zeros((n,3,3,3,3))
    for i in range(3):
        ddg[:,i,i]=(gp[0][i]-2*g+gp[1][i])/(h**2)[:,None,None]
        for j in range(i):
            z=(gf(x+h[:,None]*(D[i]+D[j]))-gf(x+h[:,None]*(D[i]-D[j]))-gf(x-h[:,None]*(D[i]-D[j]))+gf(x-h[:,None]*(D[i]+D[j])))/(4*h**2)[:,None,None]; ddg[:,i,j]=ddg[:,j,i]=z
    gi=np.linalg.inv(g); Gl=.5*(dg.transpose(0,2,1,3)+dg.transpose(0,2,3,1).transpose(0,1,3,2)*0+dg.transpose(0,3,2,1).transpose(0,1,2,3)*0)
    Gl=.5*(np.einsum('nbdc->ndbc',dg)+np.einsum('ncdb->ndbc',dg)-dg)                        # Gamma_{d,bc}
    Ga=np.einsum('nad,ndbc->nabc',gi,Gl)
    # R = g^{ac}g^{bd}( d_b d_c g_ad - d_c d_d ... ) standard formula with Christoffel symbols of the first kind
    R4=.5*(np.einsum('nbcad->nabcd',ddg)+np.einsum('nadbc->nabcd',ddg)-np.einsum('nacbd->nabcd',ddg)-np.einsum('nbdac->nabcd',ddg))+np.einsum('nebc,nead->nabcd',Ga,Gl)-np.einsum('nebd,neac->nabcd',Ga,Gl)
    R=np.einsum('nac,nbd,nabcd->n',gi,gi,R4)
    k=kf(x); dk=np.stack([(kf(x+h[:,None]*D[i])-kf(x-h[:,None]*D[i]))/(2*h)[:,None,None] for i in range(3)],1)
    nk=dk-np.einsum('neli,nej->nlij',Ga,k)-np.einsum('nelj,nie->nlij',Ga,k)
    J=np.einsum('nli,nlij->nj',gi,nk)-np.einsum('nab,njab->nj',gi,nk)
    tr=np.einsum('nab,nab->n',gi,k); k2=np.einsum('nac,nbd,nab,ncd->n',gi,gi,k,k)
    return .5*(R+tr**2-k2)-LAM, np.sqrt(np.einsum('nab,na,nb->n',gi,J,J)), R
# control of the curvature program: round sphere of radius 2 in stereographic coordinates
x=rng.normal(size=(50,3))*.3; sph=lambda x:(1/(1+(x**2).sum(-1)/16)**2)[...,None,None]*I3
m_,j_,R=muJ(sph,lambda x:0*sph(x),x,np.full(50,1e-3)); print(('PASS' if abs(R-6/4).max()<1e-6 else 'FAIL'),'control: scalar curvature of a round sphere, error %.1e'%abs(R-1.5).max())
r0,B=.25,40.
for seed in range(6):
    g,k=data(seed); u=rng.normal(size=(4000,3)); u/=np.linalg.norm(u,axis=1)[:,None]; X=u*(r0*rng.random(4000)**(1/3))[:,None]
    a,b,_=muJ(g,k,X,np.full(4000,1e-3)); base=(a-b).min(); out=[]
    for r in (1e-3,1e-4,1e-5):
        psi=lambda x:1-step(np.linalg.norm(x,axis=-1)/r-1); chi=lambda s:1-step(2*s/r0-1)
        U=lambda x:(lambda s:1+B*r**1.5*chi(s)*(s*s+r*r)**-.25)(np.linalg.norm(x,axis=-1))
        gh=lambda x:(U(x)**4)[...,None,None]*(psi(x)[...,None,None]*I3+(1-psi(x))[...,None,None]*g(x)); kh=lambda x:(1-psi(x))[...,None,None]*k(x)
        s=np.concatenate([r*rng.random(4000)*2.2,r*10**(rng.random(12000)*np.log10(r0/r))]); w=rng.normal(size=(16000,3)); w/=np.linalg.norm(w,axis=1)[:,None]; X=w*s[:,None]
        a,b,_=muJ(gh,kh,X,1e-3*np.maximum(s,r)); d=a-b; out.append((d[s<=r].min()*r,d[(s>r)&(s<=2.2*r)].min()*r,d[s>2.2*r].min()))
    good=base>0 and all(min(o)>0 for o in out[1:]) and abs(out[-1][2]-base)<.25*base+.1
    print('PASS' if good else 'FAIL','data %d: min(mu-|J|) before %.3f; after, r=1e-3,1e-4,1e-5: core*r %s, shell*r %s, outside %s'%(seed,base,*[' '.join('%.3g'%o[i] for o in out) for i in range(3)]))
