"""Fit rational data for a sign change of the volume-weighted full rotation test."""
from cpu_weighted import *
from scipy.optimize import minimize

grid=10**11
def enc(x):
    return np.rint(np.stack([x.real,x.imag],axis=-1)*grid).astype('int64').tolist()

def main():
    src=next(o for o in json.loads((HERE/'cpu_weighted_descent.json').read_text()) if o['start']=='whiten-5-3')
    c=src['geometry'];r=unpack(c['r']);w=np.array(c['weights']);w[w<1e-10]=0;w=w/w.sum()
    y=np.array(src['weighted_exact']['cost']);_,B,_=features(r);Y=np.einsum('ip,ipab->iab',y,B)
    # Open a strict conditioning margin then encode rays and costs using only rationals.
    ev,u=np.linalg.eigh(np.einsum('i,ij,ik->jk',w,r,r.conj()));a=(u*np.sqrt(np.maximum(ev,ev[-1]/1.998)/ev))@u.conj().T
    r=r@a.T;n=np.linalg.norm(r,axis=1);r/=n[:,None];w=w*(n*n);w/=w.sum()
    rays=enc(r);z=np.array(rays);z=(z[:,:,0]+1j*z[:,:,1])/grid;r=z/np.linalg.norm(z,axis=1,keepdims=True)
    F,B,U=features(r);V=planes(r)
    Q=I3-r[:,:,None]*r.conj()[:,None,:]
    mix=.002
    Y=Q@Y@Q;Y/=np.trace(Y,axis1=-2,axis2=-1).real.sum()
    Y=(1-mix)*Y+mix*Q/14
    raw=enc(Y);C=np.array(raw);C=(C[:,:,:,0]+1j*C[:,:,:,1])/grid
    Y=Q@C@Q;Y/=np.trace(Y,axis1=-2,axis2=-1).real.sum()
    y=.5*np.einsum('iab,ipba->ip',Y,B).real
    gv,rz,_=payoffs(y,B,U);v=gv.max(axis=(1,2))
    weights=[]
    D=abs(np.linalg.det(r[T]))**2
    def vol(w):m=np.prod(w[T],axis=1)*D;return m/m.sum()
    def cond(w):
        e=np.linalg.eigvalsh(np.einsum('i,ij,ik->jk',w,r,r.conj()));return 1.998*e[0]-e[-1]
    alt=minimize(lambda w:-(vol(w)@v),w,bounds=[(0,1)]*7,constraints=[dict(type='eq',fun=lambda w:w.sum()-1),dict(type='ineq',fun=cond)],method='SLSQP',options=dict(ftol=5e-14,maxiter=300))
    for k,u in enumerate([w,alt.x]):
        data=np.rint(u*10**10).astype('int64')
        data[data<10]=0;ww=data/data.sum()
        e=np.linalg.eigvalsh(np.einsum('i,ij,ik->jk',ww,r,r.conj()));cond_m=int(np.mean([e[0],e[-1]/2])*grid)
        weights.append(dict(integers=data.tolist(),m=cond_m))
        print(k,'condition',e[-1]/e[0],'weighted',vol(ww)@v,'best rotation',v.max(),'repeat',rz.max())
    mats=[]
    for ti,t in enumerate(T):
        if not any(all(row['integers'][i] for i in t) for row in weights):continue
        for h in range(4):
            A=r[t].T.copy()
            if h:
                anchor=h-1
                for l in range(3):
                    if l!=anchor:
                        A[:,l]=Q[t[anchor]]@A[:,l];A[:,l]/=np.linalg.norm(A[:,l])
            p,s,mh=np.linalg.svd(A);M=p@mh
            H=(mh.conj().T*s)@mh
            low=int(s.min()*grid/2)
            if low<100:continue
            mats.append(dict(T=list(map(int,t)),start=h,M=enc(M),H=enc(H),h=low))
    rec=dict(grid=grid,rays=rays,cost=raw,weights=weights,starts=mats)
    (HERE/'cpu_witness.json').write_text(json.dumps(rec,separators=(',',':')))
if __name__=='__main__':main()
