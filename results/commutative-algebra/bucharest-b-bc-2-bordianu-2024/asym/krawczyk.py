# Interval (Krawczyk) enclosure of the binding point (w_c, c0, kappa*) [and w_r for quotients], and of
# F_c, delta = (log|g(w_c)| - [log g(w_r)]) / F_c, theta = arg t_c / 2pi.  Rigorous for the saddle equations
# (outward-rounded mpmath.iv arithmetic); it says nothing about the asymptotic hypothesis (H) itself.
import mpmath as mp
from mpmath import iv
mp.mp.dps=40; iv.dps=40
def P(w,c,k):   return (1-k)*w*(1+w+w*w)-(c-k)*(1+2*w)*w*(1+w)-k*(1+w)*(1+w+w*w)
def Pw(w,c,k):  return (1-k)*(1+2*w+3*w*w)-(c-k)*(1+6*w+6*w*w)-k*(2+4*w+3*w*w)
def Pc(w,c,k):  return -(1+2*w)*w*(1+w)
def Pk(w,c,k):  return -w*(1+w+w*w)+(1+2*w)*w*(1+w)-(1+w)*(1+w+w*w)
def hp(w,c,k):  return (1-k)/(1+w)-(c-k)*(1+2*w)/(1+w+w*w)-k/w
def tl(w):      return 1/w+1/(1+w)-(1+2*w)/(1+w+w*w)          # t'/t
def L(ctx,z):   return ctx.log(abs(z))                           # log|z|
def reh(ctx,w,c,k): return (1-c)*L(ctx,1+w)+(c-k)*(L(ctx,1+w)-L(ctx,1+w+w*w))-k*L(ctx,w)
def logt(ctx,w): return L(ctx,w)+L(ctx,1+w)-L(ctx,1+w+w*w)
def F(ctx,X,mode):
    u,v,c,k=X[:4]; w=ctx.mpc(u,v)
    p=P(w,c,k); out=[p.real,p.imag]
    if mode=='ideal':
        mu=1-c; h0=(mu+k)*ctx.log(mu+k)-mu*ctx.log(mu)-k*ctx.log(k)
        out+= [reh(ctx,w,c,k)-h0, -logt(ctx,w)+ctx.log(k)-ctx.log(mu+k)]
    else:
        x=X[4]; xx=ctx.mpc(x,0)
        out+= [reh(ctx,w,c,k)-reh(ctx,xx,c,k), -logt(ctx,w)+logt(ctx,xx), P(x,c,k)]
    return out
def J(ctx,X,mode):
    u,v,c,k=X[:4]; w=ctx.mpc(u,v)
    a=Pw(w,c,k); pc=Pc(w,c,k); pk=Pk(w,c,k); d=hp(w,c,k); tt=tl(w)
    rows=[[a.real,-a.imag,pc.real,pk.real],[a.imag,a.real,pc.imag,pk.imag]]
    r3=[d.real,-d.imag,-L(ctx,1+w+w*w),-logt(ctx,w)]
    r4=[-tt.real,tt.imag,0,0]
    if mode=='ideal':
        mu=1-c
        r3[2]-= ctx.log(mu)-ctx.log(mu+k); r3[3]-= ctx.log(mu+k)-ctx.log(k)
        r4[2]+= 1/(mu+k); r4[3]+= 1/k-1/(mu+k)
        return rows+[r3,r4]
    x=X[4]; xx=ctx.mpc(x,0); dx=hp(xx,c,k).real; tx=tl(xx).real
    r3[2]-= -L(ctx,1+xx+xx*xx); r3[3]-= -logt(ctx,xx)
    r4[3]+= 0
    rows=[r+[0] for r in rows]; r3=r3+[-dx]; r4=r4+[tx]
    r5=[0,0,Pc(x,c,k),Pk(x,c,k),Pw(x,c,k)]
    return rows+[r3,r4,r5]
def krawczyk(mode,x0,rad):
    n=len(x0)
    Jm=mp.matrix([[mp.mpf(e) for e in row] for row in J(mp,x0,mode)]); Y=Jm**-1
    xm=[iv.mpf(e) for e in x0]; X=[iv.mpf([e-rad,e+rad]) for e in x0]
    fx=F(iv,xm,mode); JX=J(iv,X,mode)
    K=[]
    for i in range(n):
        s=xm[i]-sum(iv.mpf(Y[i,j])*fx[j] for j in range(n))
        for j in range(n):
            m=(1 if i==j else 0)-sum(iv.mpf(Y[i,l])*(JX[l][j] if not isinstance(JX[l][j],int) else iv.mpf(JX[l][j])) for l in range(n))
            s+= m*(X[j]-xm[j])
        K.append(s)
    ok=all(K[i].a>X[i].a and K[i].b<X[i].b for i in range(n))
    return ok,K
def g(ctx,w): return (1+2*w)/(1+w)**2
if __name__=='__main__':
    from saddle import crit,saddles
    for mode,cg,kg in (('ideal',0.7842,0.24),('quot',0.4382,0.165)):
        c0,k0=crit(mode,mp.mpf(cg),mp.mpf(kg)); wr,wc=saddles(c0,k0); w=wc[0]
        x0=[mp.re(w),mp.im(w),c0,k0]+([wr[0]] if mode=='quot' else [])
        for _ in range(3):    # polish
            Jm=mp.matrix([[mp.mpf(e) for e in row] for row in J(mp,x0,mode)]); fx=mp.matrix(F(mp,x0,mode))
            x0=list(mp.matrix(x0)-Jm**-1*fx)
        ok,K=krawczyk(mode,x0,mp.mpf(10)**-25)
        print(mode,'Krawczyk K(X) inside X:',ok)
        assert ok, 'Krawczyk test failed (%s)' % mode
        names=['Re w_c','Im w_c','c0','kappa*','w_r']
        for nm,Ki in zip(names,K): print('   %-7s in [%s, %s]'%(nm,mp.nstr(Ki.a,28),mp.nstr(Ki.b,28)))
        u,v,c,k=K[:4]; W=iv.mpc(u,v); tc=W*(1+W)/(1+W+W*W)
        if mode=='ideal': tcomp=k/(1-c+k); lgr=0
        else: X5=K[4]; tcomp=X5*(1+X5)/(1+X5+X5*X5); lgr=iv.log(g(iv,X5))
        Fc=L(iv,1-tc)-iv.log(1-tcomp); delta=(L(iv,g(iv,W))-lgr)/Fc
        th=iv.atan2(tc.imag,tc.real)/(2*iv.pi)
        print('   F_c in',Fc,'\n   delta in',delta,'\n   1-delta in',1-delta,'\n   theta in',th)
        if mode=='ideal':   # certified enclosures, read back by r4_cert.py and gap_cert.py (containment check)
            with open('krawczyk_ideal.txt','w') as f, mp.workdps(70):
                for nm,X in (('c0',K[2]),('kappa',K[3]),('Fc',Fc),('theta',th)):
                    f.write('%s %s %s\n'%(nm,mp.nstr(mp.mpf(X.a)-mp.mpf(10)**-44,45),mp.nstr(mp.mpf(X.b)+mp.mpf(10)**-44,45)))   # outward by 1e-44 (covers printing)
