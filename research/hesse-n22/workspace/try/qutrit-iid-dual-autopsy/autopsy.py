"""Floating reconstruction of a finite LP dual. 'Raw' refers to the normalized LP rows."""
from features import *
from pathlib import Path
import csv
root=Path(__file__).resolve().parent
def get():
    a=np.load(root.parent/'qutrit-iid-cost-grams'/'a1.npz')
    M=a['weights']
    active=np.flatnonzero(M>1.e-9)
    mu=M[active]
    print('source rows',len(M),'active',len(active),'mass',mu.sum(),'discarded',M[M<=1.e-9].sum(),'gap',a['gap'])
    r=a['rows'][a['idx'][active]];C=a['cost'][active]
    V,Q=build(r)
    pi,A,J=expand(r,C)
    G=V.conj()@V.swapaxes(1,2)
    d=np.linalg.det(G).real
    s=tr(A)
    eigen=np.linalg.eigvalsh(Q.conj().swapaxes(-1,-2)@A@Q)
    delta=eigen[:,:,0]/s
    x=ct(shift(pi),shift(pi,-1))
    print("ranges trace sum",s.sum(1).min(),s.sum(1).max(),"lowest plane eigenvalue",eigen.min(),"minimum det",d.min())
    return a,active,mu/mu.sum(),pi,x,d,s,delta,J,r,C
def distribution(x,p,ends):
    p=np.broadcast_to(p,x.shape).flatten()
    p=p/p.sum()
    i=x.ravel().argsort()
    a=x.ravel()[i];b=p[i].cumsum()
    print('mean',p@x.ravel(),'quantiles',np.interp([0,.01,.05,.1,.25,.5,.75,.9,.95,.99,1],b,a))
    print('CDF',[(float(t),round(float(p[x.ravel()<=t].sum()),7))for t in ends])
def run():
    a,active,m,pi,x,d,s,delta,J,r,C=get()
    order=m.argsort()[::-1]
    with open(root/'support.csv','w')as outfile:
        w=csv.writer(outfile,lineterminator='\n')
        w.writerow(['row','shape','mu','D']+['delta'+str(i)for i in range(3)]+['price'+str(i)for i in range(3)]+['opposite_x'+str(i)for i in range(3)]+['coord'+str(i)for i in range(5)]+['cost'+str(i)for i in range(12)])
        for k in order:w.writerow([active[k],a['idx'][active[k]],m[k],d[k],*delta[k],*s[k],*x[k],*r[k],*C[k]])
    print('individual delta')
    distribution(delta,m[:,None],[1.e-6,.001,.006,.01,.025,.05,.1,.15,.2,.25,.3,.35,.4,.45])
    print('minimum delta')
    distribution(delta.min(1),m,[1.e-6,.001,.006,.01,.025,.05,.1,.15,.2,.25,.3,.35])
    print('D')
    distribution(d,m,[1.e-7,.01,.1,.2,.3,.375,.4,.5,.6,.75])
    print('coplanar distinct',m@((d<1.e-7)&(J.sum(1)==0)),'one pair',m@(J.sum(1)==1),'all equal',m@(J.sum(1)==3))
    for name,F in [('raw',np.ones_like(s)),('s_i^2',s*s),('s_j s_k',shift(s)*shift(s,-1))]:
        E=lambda X:np.sum(m[:,None]*F*X)/np.sum(m[:,None]*F)
        print(name,'x_jk',E(x),'nu_opposite',E(x*x)-1/6,'H_opposite',E(J),'E[D]',E(d[:,None]),'E[D^2]',E(d[:,None]**2))
        print('  H incident',E((shift(J)+shift(J,-1))/2),'triple',E(J*shift(J)),'x incident',E((shift(x)+shift(x,-1))/2))
    E=lambda X:np.sum(m[:,None]*s*s*X)/np.sum(m[:,None]*s*s)
    print('marked tilt diagnostics H',E(J),'nu',E(x*x)-1/6)
    for k in [0,.001,.01,.05,.1,.15,.2,.25,.3,.35,.4,.45,.5]:
        y=(delta<=k+1.e-7)
        if E(y)>0:
            print('tilt delta <=',k,'mass',E(y),'H',E(y*J)/E(y),'D',E(y*d[:,None])/E(y),'nu',E(y*x*x)/E(y)-1/6)
    print('max H covariance with bounded mark',max(abs(E((delta<=k)*J)-E(delta<=k)*E(J))for k in delta.ravel()))
    print('max D covariance with bounded mark',max(abs(E((delta<=k)*d[:,None])-E(delta<=k)*2/9)for k in delta.ravel()))
    for name,q in [('low delta',(delta<=.2)),('relative plane determinant',4*delta*(1-delta)),('relative eigenvalue share',np.clip(2*delta,0.,1.))]:
        print(name,'D identity error',E(q*(d[:,None]-2/9)),'H covariance',E(q*(J-E(J))),'other-pair x2 covariance',E(q*(x*x-E(x*x))))
    print('top rows: index mu D delta[3]')
    for i in order[:6]:print(active[i],m[i],d[i],delta[i])
if __name__=="__main__":run()
