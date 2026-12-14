from best import *
import sys
sys.path.insert(0,'../qutrit-adjugate-prices')
from scout import triples,frames,mat,haar
def loss(U,p,y,R):
    J=triples(len(U))
    l=abs(U)**2@y
    z=abs(U)**2@(y*y)
    UJ=U[J]
    D=abs(np.linalg.det(UJ))**2
    pr=27*D*np.prod(p[J],axis=1)
    w=(1/l)[J]
    F=np.linalg.svd(UJ*y,compute_uv=False).sum(1)**2/l[J].sum(1)
    V=np.linalg.svd(UJ*y*w[:,:,None]**.5,compute_uv=False).sum(1)**2/3
    a=(R*l-z)/2
    if a.min()>0:
        t=1/a[J];W=np.linalg.svd(UJ*y*t[:,:,None]**.5,compute_uv=False).sum(1)**2/(l[J]*t).sum(1)
    else:W=V
    vv=np.maximum(np.maximum(V,F),W)
    G=UJ*y
    L=l[J].sum(1)
    B=a[J].sum(1)
    ar=np.roll(y,1)*np.roll(y,2)
    k=np.cross(UJ,np.roll(UJ,1,axis=1))
    e2=np.sum(np.abs(k*ar)**2,axis=(1,2))
    E=e2+2*np.prod(y)*np.sqrt(R*L*D)-B**2
    N=4*np.prod(y)**2*R*D-(B**2-e2)**2/L
    return np.array([F.max()-R,vv.max()-R,pr@E,pr@N,pr@N/(1+abs(pr@N))])
if __name__=='__main__':
    rng=np.random.default_rng(998)
    for th in [0,np.pi/6,np.pi/3]:
        for d in [.25,.5,1,1.22,1.41,1.8,2.2,2.4]:
            y=eig(d,th)
            if min(y)<0:continue
            R=upper(y).sum()
            data=[]
            for name,U,p in frames():
                for j in range(80):
                    X=U@np.linalg.qr(mat(3,3))[0] if j else U
                    data.append(loss(X,p,y,R)[:4])
            Z=np.stack(data)
            print('angle %.4f d %.2f'% (th,d),'R %.6f'%R,'min',np.round(Z.min(0)/d**2,6),'num', (Z<0).sum(0))
