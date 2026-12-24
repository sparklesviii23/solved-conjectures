"""Checks of the formulas and of Theorems 1, 5 and 6 of PROOF.md."""
import numpy as np, itertools
from chem import constants, state, solve_h, pco2, newton
bad=0
def check(n,c,t=''):
    global bad; bad+=not c; print(('PASS ' if c else 'FAIL ')+n+(': '+t if t else ''))
rng=np.random.default_rng(5); N=400000
T,S=rng.uniform(-1.8,35,N),rng.uniform(5,42,N); k=constants(T,S); A=rng.uniform(1.0e-3,4e-3,N); h=10**rng.uniform(-9.5,-6,N); s=state(h,A,k); q=s['C']>1e-5; K0,K1,K2,KB,Kw,B=k
check('Theorem 1(a): p is convex in DIC at fixed alkalinity, all states',(s['pCC'][q]>0).all(),'%d states'%q.sum())
# carbonate threshold
a=s['p']*K0; c=a*K1*K2/h**2; cs=B*KB*(KB*h+3*KB*K2+h*K2)/(KB+h)**3+Kw*K2/h**2+h+3*K2; Hdir=s['pCC']*s['eta']**2+2*s['pCA']*s['eta']+s['pAA']
r=q&(abs(c/cs-1)>1e-6); check('Theorem 1(b): curvature at constant pCO2 is positive exactly when [CO3] > c*',((Hdir>0)==(c>cs))[r].all(),'both signs present: %s'%(set((c>cs)[r])=={True,False}))
# general positivity in the cone, open ocean and coastal surface states
z=(s['p']>50e-6)&(s['p']<2000e-6)&(S>25)&(A>1.6e-3)&(A<2.8e-3); print('     surface states: %d, [CO3]/c* >= %.1f, largest c* %.0f umol/kg, m_minus - eta >= %.4f, |m_minus - C/A| <= %.3f'%(z.sum(),(c/cs)[z].min(),cs[z].max()*1e6,(s['mminus']-s['eta'])[z].min(),abs(s['mminus']-s['C']/A)[z].max()))
check('surface states (pCO2 50 to 2000 uatm, S 25 to 42, alkalinity 1600 to 2800): [CO3] > c* and m_minus > eta',((c>cs)&(s['mminus']>s['eta']))[z].all())
u=rng.random(N); r1,r2=u*s['mminus'],rng.random(N)*s['mminus']; w1,w2=rng.uniform(0,2,N),rng.uniform(0,2,N)
H=lambda c1,a1,c2,a2:s['pCC']*c1*c2+s['pCA']*(c1*a2+c2*a1)+s['pAA']*a1*a2
check('Theorem 1(c): curvature form >= 0 for all pairs in the cone C <= m_minus A',(H(r1-w1,1,r2-w2,1)[z]>-1e-6).all() and (H(-1,0,r2,1)[z]>-1e-6).all())
check('Theorem 6: cross curvature with extra CO2 is <= 0 in the cone',((s['pCC']*r1+s['pCA'])[z]<1e-6).all())
# carbonate only: exact convexity by the cone a c >= (K2/K1) b^2
k0=(K0,K1,K2,KB,Kw*0,B*0); s0=state(h,A,k0); x=s0['C']/(A+h); y=(s0['pCC']*x*x+2*s0['pCA']*x+s0['pAA'])/s0['pCC']
check('carbonate alkalinity only: flat direction is C/A',abs(y[z]).max()<1e-6,'%.1e'%abs(y[z]).max())
# box oceans with subsets: submodular set function, attribution bracket, ordering rule, atmosphere effect
def boxes(seed,paend,sub,kind,air=None,steps=160,dt=.25):
    g=np.random.default_rng(seed); m,ns=5,3; X=g.exponential(1,(m,m))*(.05+g.random((m,m))); X=(X+X.T)/2; np.fill_diagonal(X,0); vol=np.array([1,1,1,6,30.]); L=(np.diag(X.sum(0))-X)/vol[:,None]*.3; P=np.linalg.inv(np.eye(m)+dt*L)
    kk=constants(np.array([18.,20.,22.]),np.full(3,35.)); A0=2.3e-3; e=(L,P,vol,kk)
    A=np.full(m,A0); Ce,H=newton(np.full(3,400e-6*1e9),A[:3],1e9,kk,np.full(3,1e-8)); C=np.full(m,Ce.mean()); C[:3]=Ce; ka=np.array([.3,.5,.8]); src=np.zeros((4,m)); src[0,0]=src[1,1]=src[2,2]=src[3,0]=8e-6
    pa=400e-6; I0=None; Cs=0
    for t in range(steps):
        a=np.zeros(m); c=np.zeros(m)
        for i in sub:
            if kind=='OAE' or (kind=='mix' and i%2==0): a+=src[i]
            else: c-=src[i]
        A=P@(A+dt*a); C=P@(C+dt*c); Cs+=dt*(c*vol).sum()
        Cn,H=newton(C[:3]+dt*ka*(400e-6+(paend-400e-6)*(t+1)/steps),A[:3],dt*ka,kk,H); C[:3]=Cn
    return (C*vol).sum()-Cs
for kind in ('OAE','DOR','mix'):
    sm=[];br=[];od=[];at=[]
    for seed in range(4):
        U={}; full=(0,1,2,3)
        for r in range(5):
            for s_ in itertools.combinations(full,r): U[s_]=boxes(seed,600e-6,s_,kind)
        V=lambda x:U[tuple(sorted(x))]-U[()]
        for r in range(5):
            for s_ in itertools.combinations(full,r):
                rest=[i for i in full if i not in s_]
                for i,j in itertools.combinations(rest,2): sm.append(V(s_+(i,))+V(s_+(j,))-V(s_)-V(s_+(i,j)))
        first=[V((i,)) for i in full]; last=[V(full)-V([j for j in full if j!=i]) for i in full]; sh=[]
        for i in full:
            t=0
            for r in range(4):
                for s_ in itertools.combinations([j for j in full if j!=i],r): t+=[1/4,1/12,1/12,1/4][r]*(V(s_+(i,))-V(s_))
            sh.append(t)
        br+=[min(f-x,x-l) for f,x,l in zip(first,sh,last)]; br+=[sum(first)-V(full),V(full)-sum(last)]; at.append(min((boxes(seed,600e-6,(i,),kind)-boxes(seed,600e-6,(),kind))-(boxes(seed,450e-6,(i,),kind)-boxes(seed,450e-6,(),kind)) for i in full))
    check('Theorem 5 (%s): second differences >= 0 (submodular)'%kind,min(sm)>-1e-14,'%d pairs, smallest %.1e'%(len(sm),min(sm))); check('Theorem 5 (%s): last-in <= Shapley <= first-in'%kind,min(br)>-1e-14); check('Theorem 6 (%s): more uptake with higher atmospheric CO2'%kind,min(at)>0,'smallest gain %.1e'%min(at))
print('test_theory:','ALL PASS' if not bad else '%d FAIL'%bad)
