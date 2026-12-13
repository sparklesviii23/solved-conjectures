"""Double-precision re-evaluation of rounded endpoint data and saved runs."""
from trine import *
from pathlib import Path
from collections import Counter
import csv
def endpoint():
    r,u=family(33/289)
    for d,f0,f2,L,b in [(900,1094,110,5,1120),(3500,1200,1060,10.5,3110)]:
        A=np.stack([np.diag([1.e4-d,d,0]),np.diag([f0,0,f2]),*[545*L*(I-P(q)-P(I[1]))+b*P(I[1])for q in r[2:]]])
        s=A.trace(axis1=1,axis2=2).real
        C=A-.069*s[:,None,None]*I
        print('d',d/10000,'prices',s,'fractions',np.linalg.eigvalsh(A)[:,1]/s)
        H0=np.stack([C[i]-C[j]+.793*s[j]*I for i in range(5)for j in range(5)if i!=j])
        def stats(M):
            U=M[:,::2,::2]
            print('flag',round(M[:,1,1].real.min(),6),'diag',round(U.diagonal(axis1=1,axis2=2).real.min(),6),'det',round(np.linalg.det(U).real.min(),6))
        stats(H0)
        print('binary minimum',np.linalg.eigvalsh(H0).min())
        for k,z in enumerate([[[90,-1069,-1051,900,0,1120],[-942,-670,-961,900,1120,1120]],[[40,-1440,-3030,2470,0,2110],[-1600,-960,-3500,2770,2180,2180]]][d==3500]):
            v,w,z2,*off=z
            G=np.diag([v,0,z2]).astype(complex)
            G[0,2]=w*(np.exp(-1j*np.pi/3)if k else 1);G[2,0]=G[0,2].conj()
            J=[0,2,3]if k else [0,1,2]
            W=A[J]-G-I*np.array(off)[:,None,None]
            print('triple',J,'margin',v+z2+sum(off)-.069*sum(s[J]))
            stats(W)
def saved():
    c=Counter();worst=0.;vmax={}
    for path in sorted(Path('global').glob('*.npz'))+[Path('d9.npz'),Path('d10.npz')]:
        t=np.load(path)
        r,u,A=t['r'],t['u'],t['A']
        d=float(t['delta'].ravel()[0])
        s=np.trace(A,axis1=-2,axis2=-1).real
        err=max(np.linalg.norm(r.T@(u[:,None]*r.conj())-I),np.linalg.norm(A@r[...,None]),np.linalg.norm(A[0]-s[0]*np.diag([1-d,d,0])),d-min(np.linalg.eigvalsh(A)[:,1]/s))
        worst=max(worst,err)
        v=float(t['v'])
        if path.parent.name=='global':
            c[round(d,3)]+=int(v>1.e-6)
            vmax[round(d,3)]=max(v,vmax.get(round(d,3),-10.))
        else:
            val=game(r,[0],d,grad=True)[0]
            print(path,'saved',v,'re-solved',val,'unrestricted labels',game(r,range(len(r)),d,grad=True)[0])
    print('positive restricted endpoints',sorted(c.items()),'largest',sorted(vmax.items()),'worst data residual',worst)
    print('statuses',Counter(r['status'] for r in csv.DictReader(open('global/report.csv'))))
    for k in range(5,36,5):
        t=np.load('fit%02d-fresh.npz'%k); p=t['price']
        y=p[:,1:].reshape(-1,2,4)
        share=.5-.5*np.sqrt((y[...,0]-y[...,1])**2+4*(y[...,2]**2+y[...,3]**2))/(y[...,0]+y[...,1])
        print(k,'min ordinary share',share.min(),'reduced margin',float(np.load('fit%02d.npz'%k)['gap']),'fresh scores below -1e-7',np.sum(t['loss']< -1.e-7),'of',len(p))
if __name__=='__main__':
    endpoint()
    saved()
