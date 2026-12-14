"""Independent SVD check of the floating minima, plus summaries of the full sweep."""
from pathlib import Path
import numpy as np
from itertools import combinations
def check(path):
    d=np.load(path);X,p,u=d['X'],d['p'],d['row']
    assert np.max(abs(X.conj().T@(p[:,None]*X)-np.eye(3)/3))<1.e-12
    t,r,R=u[5:8];s=np.array([1.,t,t*r]);s/=s.sum()
    h=1/s;h/=h.sum()
    b=(1-R)/(1-s@s)
    K=(1-h@h)*np.sqrt(R)
    vals=[];margins=[]
    for J in combinations(range(len(p)),3):
        V=X[list(J)].T
        S=V@V.conj().T
        D=abs(np.linalg.det(V))**2
        L=s@S.diagonal().real
        F=sum(h[j]**2*np.linalg.det(np.delete(np.delete(S,j,axis=0),j,axis=1)).real for j in range(3))
        A=((3-h@S.diagonal().real)/2-b*L)**2-F
        E=K*np.sqrt(D*L)-A
        pr=27*D*np.prod(p[list(J)])
        sq=K*K*L*D-A*A
        vals.append([pr,pr*D,pr*E,pr*sq,pr*sq/L,E if D>1.e-16 else -10])
        margins.append((np.linalg.svd(s[:,None]*V,compute_uv=False).sum()**2/L-R)/(1-s@s))
    z=np.array(vals)
    assert np.max(abs(np.array([1,u[4],*u[8:11]])-z[:,:5].sum(0)))<2.e-10
    assert abs(z[:,5].max()-u[12])<2.e-10
    assert max(margins)>1.e-9
    return max(margins)
if __name__=='__main__':
    files=sorted(Path('.').glob('worst_*.npz'))
    print('independent polar SVD replays',len(files),'minimum actual normalized margin',min(map(check,files)))
    if not Path('raw.npz').exists():raise SystemExit
    x=np.load('raw.npz')['data']
    for u in [x,x[x[:,3]>=.02],x[x[:,6]>=.087], x[(x[:,6]>=.087)&(x[:,3]>=.02)],x[(x[:,6]>=.13)&(x[:,3]>=.02)]]:
        print(len(u),u[:,8:].min(0).round(8),(u[:,8:]< -1e-8).sum(0))
    z=x[x[:,11]< -1.e-8]; print('r ratios',np.unique(z[:,6],return_counts=True),'family codes',np.unique(z[:,2],return_counts=True),'nu range',np.min(z[:,3]),np.max(z[:,3]))
    np.savetxt('failed_means.csv',z,delimiter=',',header='frame,n,family,nu,z,t,r,R,plain,square,divide,two,best,plane,two_or_plane,best_or_plane')
    for n in range(7,10):
        y=x[(x[:,3]>=.02)&(x[:,6]>=.087)&(x[:,1]==n)]
        print('large nu and r >= .087',n,len(y), 'plain min',y[:,8].min(), 'best min',y[:,12].min())
