import numpy as np
def polys(l,phi):
    """convex polygon from edge lengths l (...,N) with fixed edge directions phi+pi/2 ; vertices (...,N,2)"""
    e=np.stack([-np.sin(phi)*l,np.cos(phi)*l],-1); v=np.cumsum(e,-2); return v
def props(v):
    w=np.roll(v,-1,-2); c=v[...,0]*w[...,1]-v[...,1]*w[...,0]; A=c.sum(-1)/2; G=((v+w)*c[...,None]).sum(-2)/6/A[...,None]; return A,G
def cap(v,th,rho,it=60):
    """v (...,N,2) counterclockwise; for each th: cap in direction u=(cos,sin) with area rho*A.  returns U=(B-G).u, dU=(B-G).u', L chord length"""
    A,G=props(v); v=v-G[...,None,:]; u=np.stack([np.cos(th),np.sin(th)],-1); p=np.stack([-np.sin(th),np.cos(th)],-1)
    y=np.einsum('...ni,mi->...mn',v,u); x=np.einsum('...ni,mi->...mn',v,-p)          # frame: x to the right, y up (u up); orientation kept
    y2=np.roll(y,-1,-1); x2=np.roll(x,-1,-1); T=rho*A[...,None]
    lo=y.min(-1); hi=y.max(-1)
    def area(t):
        a=y-t[...,None]; b=y2-t[...,None]; ap=np.maximum(a,0); bp=np.maximum(b,0); den=np.where(b==a,1,b-a); s0=np.where(a>=0,0,np.where(b>0,-a/den,0)); s1=np.where(b>=0,1,np.where(a>0,-a/den,0)); s1=np.maximum(s1,s0)
        return a,b,s0,s1,(-(x2-x)*((s1-s0)*a+(b-a)*(s1**2-s0**2)/2)).sum(-1)
    t=(lo+hi)/2
    for k in range(it):
        a,b,s0,s1,F=area(t); up=F>T; lo=np.where(up,t,lo); hi=np.where(up,hi,t)
        X0=x+(x2-x)*np.where(b==a,0,-a/np.where(b==a,1,b-a)); cr=(a>0)!=(b>0); L=np.abs(np.where(cr,X0*np.sign(b-a),0).sum(-1))
        tn=t+(F-T)/np.maximum(L,1e-12); tn=np.where((tn>lo)&(tn<hi),tn,(lo+hi)/2)
        if np.max(np.abs(tn-t))<1e-15: t=tn; break
        t=tn
    a,b,s0,s1,F=area(t); dx=x2-x; db=b-a
    P=lambda n:(s1**n-s0**n)/n
    My=(-(dx)*(a*a*P(1)+2*a*db*P(2)+db*db*P(3))/2).sum(-1)
    Mx=(-dx*(x*a*P(1)+(x*db+dx*a)*P(2)+dx*db*P(3))).sum(-1)
    X0=x+dx*np.where(db==0,0,-a/np.where(db==0,1,db)); cr=(a>0)!=(b>0); L=np.abs(np.where(cr,X0*np.sign(db),0).sum(-1))
    return My/T+t*0+ (t*F)/T, -Mx/T, L        # U, dU/dtheta , chord
def close(l,phi):
    """project to closed polygons"""
    C=np.stack([np.cos(phi),np.sin(phi)]); return l-C.T@np.linalg.solve(C@C.T,C@l)
if __name__=='__main__':
    N=64; phi=2*np.pi*np.arange(N)/N; rng=np.random.default_rng(1); l=close(np.maximum(1+.5*rng.normal(size=N),0),phi); v=polys(l,phi); th=np.linspace(0,2*np.pi,2001)
    for rho in (.1,.5,.8):
        U,dU,L=cap(v,th,rho); print(rho,abs(np.gradient(U,th)[1:-1]-dU[1:-1]).max(), abs(np.gradient(dU,th)[1:-1]+U[1:-1]-(L**3/12/(rho*props(v)[0]))[1:-1]).max(), U.min(),U.max(), 'sym',abs(U[:1000]-U[1000:2000]).max())
