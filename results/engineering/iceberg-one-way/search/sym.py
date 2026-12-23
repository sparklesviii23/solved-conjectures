"""class: cos(m phi) P_n^m(z), m even, (-1)^(n+m/2)=-1. LP for |grad v| >= m*w with fixed direction field, started from the Varkonyi-Domokos function"""
import sys,numpy as np,time
from scipy.special import lpmv
from scipy.optimize import linprog
def idx(degs): return [(n,m) for n in degs for m in range(0,n+1,2) if (n+m//2)%2==1]
def funcs(z,ph,nm):
    """value, d/dtheta (theta=colat), (1/sin) d/dphi; normalised by max-ish factor"""
    th=np.arccos(z); s=np.sin(th); V=[];T=[];P=[]
    for n,m in nm:
        k=1/np.abs(lpmv(m,n,np.linspace(-1,1,401))).max()
        p=lpmv(m,n,z)*k; pm=lpmv(m,n-1,z)*k if n-1>=m else 0*z
        dth=(n*z*p-(n+m)*pm)/s
        V.append(p*np.cos(m*ph)); T.append(dth*np.cos(m*ph)); P.append(-m*p*np.sin(m*ph)/s)
    return np.array(V).T,np.array(T).T,np.array(P).T
def gom(z,ph,c):
    la=np.pi/2-np.arccos(z); f=lambda x:np.pi*((np.exp(x/(np.pi*c)+1/(2*c))-1)/(np.exp(1/c)-1)-.5)
    a=np.cos(ph)**2*np.cos(f(la))**2; b=np.sin(ph)**2*np.cos(f(-la))**2; a=a/(a+b); return a*np.sin(f(la))-(1-a)*np.sin(f(-la))
def grid(nz=70,np_=40,pw=.985):
    t=np.linspace(0,1,nz+1)[1:]; z=np.cos(np.pi*(1-t)/2*1.0+0)  # equal steps in colatitude, z in (0,1]
    th=np.linspace(.04,np.pi/2,nz); z=np.cos(th); ph=np.linspace(0,np.pi/2,np_); Z,P=np.meshgrid(z,ph,indexing='ij'); return Z.ravel(),P.ravel()
def crit(c,nm,n=1200,k=720):
    """count local minima of |grad| zeros: number of grid cells where both comps change sign, away from the poles"""
    th=np.linspace(.02,np.pi-.02,n); ph=np.linspace(0,np.pi/2,k)+1e-4; Z,P=np.meshgrid(np.cos(th),ph,indexing='ij'); _,T,Q=funcs(Z.ravel(),P.ravel(),nm); g=np.hypot(T@c,Q@c)/np.sin(np.arccos(Z.ravel())); return g.min()
if __name__=='__main__':
    Z,P=grid(); S=np.sin(np.arccos(Z)); h=1e-5; T0=time.time()
    # direction field: Gomboc function whose first moment vanishes
    from scipy.optimize import brentq
    x,w=np.polynomial.legendre.leggauss(300); p=(np.arange(200)+.5)*np.pi/200; X_,P_=np.meshgrid(x,p,indexing='ij')
    mom=lambda c:(gom(X_,P_,c).mean(1)*x*w).sum(); cs=np.linspace(.15,1.2,22); ms=[mom(c) for c in cs]; print('moment',np.round(ms,4).tolist())
    i=[j for j in range(len(cs)-1) if ms[j]*ms[j+1]<0]; c0=brentq(mom,cs[i[0]],cs[i[0]+1]); print('c0',c0)
    th=np.arccos(Z); g1=(gom(np.cos(th+h),P,c0)-gom(np.cos(th-h),P,c0))/(2*h); g2=(gom(Z,P+h,c0)-gom(Z,P-h,c0))/(2*h)/S; ng=np.hypot(g1,g2); E0=(g1/ng,g2/ng); print('min |grad|/sin of the Gomboc function',(ng/S).min())
    def lp(E,degs,cur=None,tr=None):
        nm=idx(degs); _,T,Q=funcs(Z,P,nm); A=E[0][:,None]*T+E[1][:,None]*Q; b=[(-1,1)]*len(nm) if cur is None else [(x-tr,x+tr) for x in cur]
        r=linprog(np.r_[np.zeros(len(nm)),-1],A_ub=np.c_[-A,S],b_ub=np.zeros(len(Z)),bounds=b+[(None,None)],method='highs'); return r.x[:-1],r.x[-1],T,Q,nm
    def improve(E,degs,it=25):
        c,m,T,Q,nm=lp(E,degs)
        if m<=1e-9: return c,m,nm,E
        for k in range(it):
            a,b=T@c,Q@c; n=np.hypot(a,b); E=(a/n,b/n); c2,m2,T,Q,nm=lp(E,degs)
            if m2<m+1e-5: break
            c,m=c2,m2
        return c,m,nm,E
    c,m,nm,E=improve(E0,range(2,20)); print('D=19',m,crit(c,nm)); Ebest=E
    np.savez('sym_E.npz',E0=E[0],E1=E[1])
    for D in range(16,4,-1):
        c,m,nm,E2=improve(E,range(2,D+1)); print('D',D,'m %.4f'%m,'n',len(nm),'min|g|/sin fine %.4f'%crit(c,nm) if m>0 else '',np.round(c,3).tolist() if len(nm)<10 else '',flush=True)
        if m>1e-6: E=E2; np.savez('sym_E.npz',E0=E[0],E1=E[1],D=D)
        else: break
    print(time.time()-T0)
