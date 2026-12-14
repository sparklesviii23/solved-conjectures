"""Numerical Douglas-Rachford projection in a Gram-scaled norm. No proof until packed and checked."""
import polish,sys,time
from polish import np,la,tr,Chol,metric
def project(P,file,dst,power=.72,floor=2e-11,omega=1.5,steps=150):
    blocks,Z,D=P
    data=np.load(file)
    z=data['z'].copy();x=data['x'];k=0
    z[:-1]-=la.lstsq(D[:,:-1],D@z,cond=1e-8)[0]
    W=[]
    for b in blocks:
        n=len(b.sc)
        b.x=np.r_[x[k:k+n]/b.sc,0.]; k+=n
        b.H.fill(0)
        for h in b.groups:
            metric(h,b.x,b.H,floor,power)
            h.inv=tr(h.G)/np.sum(h.G*h.G,axis=1)[:,:,None]
        b.H[:,-1]=0;b.H[-1,:]=0;b.H[-1,-1]=1
        b.K=Chol(b.H)
        W.append(b.K.lower(b.U))
    assert k==len(x)
    W=np.vstack(W)
    L=Chol(W.T@W)
    best=np.inf
    for it in range(steps+1):
        err=[];gap=0
        for b in blocks:
            b.pos=np.empty_like(b.x)
            for h in b.groups:
                y=h.inv@h.unpack(b.x)@tr(h.inv)
                l,u=np.linalg.eigh(y)
                gap+=np.sum(l.clip(max=0)**2)
                r=h.G@u
                h.put((r*l.clip(0)[:,None,:])@tr(r),b.pos)
            err.append(abs(b.P[0]@z+b.P[1]@b.pos[:-1]).sum())
            w=2*b.pos-b.x if omega else b.pos
            b.f=b.C@z+b.A@w;b.f[-1]=0
        score=err[0]*2+err[1]
        if it%10==0 or it==steps or score<1e-7:print('step',dst,it,round(time.monotonic(),1),z[-1],*err,np.sqrt(gap),flush=True)
        if score<best:
            best=score;np.savez(dst,z=z,x=np.concatenate([b.sc*b.pos[:-1] for b in blocks]))
        if score<1e-8 or not np.isfinite(score) or score>1e3 or it==steps:break
        dz=-L.solve(W.T@np.concatenate([b.K.lower(b.f[:,None])[:,0] for b in blocks]))
        z+=Z@dz
        for b in blocks:
            y=b.A.T@b.K.solve(b.f+b.U@dz)
            for h in b.groups:h.put(h.M@h.unpack(y)@h.M,y)
            if omega:b.x+=omega*(b.pos-b.x-y)
            else:b.x=b.pos-y
if __name__=='__main__':
    v=sys.argv[1]
    src=sys.argv[2] if len(sys.argv)>2 else '../qutrit-conditional-harmonics/h763.npz'
    P=polish.load(float(v))
    for j,args in enumerate([(.78,1.e-11,1.45,130),(.7,1.e-11,1.5,180),(.83,1.e-12,0,180)]):
        try:project(P,src,'h'+v.split('.')[1]+'_d'+str(j),*args)
        except Exception as e:print(type(e),e,flush=True)
