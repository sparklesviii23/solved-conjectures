"""Compares the parts of the bounds in check_radius.py with the second implementation of the map (second_map.py), on three tiles.

(i) cell errors only, (ii) one parameter at a time, (iii) kernel remainders with the worst signs: each quotient (value)/(bound) must be below 1.
(iv) the entries of the derivative matrices K, LO, Tq must contain the derivatives of the second implementation.
(v) the last step, condition (5), is assembled again from these entries.  (vi) the kernel remainders are compared with the formulas of Lemma 2."""
import sys
import numpy as np, inspect, check_radius as C, second_map as own
np.seterr(all='ignore'); rng=np.random.default_rng(21)
src=inspect.getsource(own.calF).replace("def calF(e,m,F2,y,h,s,d,ee,g,f,q,dl,er,kern=None):","def calJ(e,m,F2,y,h,s,d,ee,g,f,q,dl,er,JF=None):").replace("    Ma=mom(a0,P0,P1); Mg=mom(g0,Q0,Q1);","    Ma=mom(a0,P0,P1); Mg=mom(g0,Q0,Q1); RAW=(Ma,Mg)\n    if JF is not None: Ma,Mg=[(j[0],j[1],j[4]-j[0]+u0*IB+u1*IA,j[5]-j[1]+u0*IyB+u1*IyA,j[4],j[5]) for j,u0,u1 in ((JF[0],P0,P1),(JF[1],Q0,Q1))]\n   ").replace("Td=Td,","Td=Td,RAW=RAW,")
ns=dict(own.__dict__); exec(src,ns); calJ=ns['calJ']
def ev(par,c,dc,cp,dp,D,N,S,er,JF=None):
    dy=2/N; h=dy/S; off=(np.arange(S)+.5)*h-dy/2; y=(np.arange(N*S)+.5)*h; r={};dl={}
    for i,q in enumerate(C.RN):
        cen=c[q][0]+sum(cp[v][q][0]*dp[v] for v in C.PV)+D[i*N:(i+1)*N]; r[q]=np.repeat(cen,S)+np.tile(off,N)*np.repeat(dc[q][0],S); dl[q]=np.repeat(dc[q][0],S)
    q=c['qd'][0,0]+sum(cp[v]['qd'][0,0]*dp[v] for v in C.PV)+D[-1]
    o,qn,st=calJ(par[0],par[1],par[2],y,h,r['s'],r['d0'],r['ds'],r['dg'],r['f'],q,dl,er,JF); return o,qn,st,r,q
good=True
for a in ((.097,.1,.4446,.45,0.,1.,128),(.045,.0515,.0435,.1066,0.,1.,64),(.16544,1/6,1/3,1/3,.25,.25,256)):
    N=a[6]; S=16; bx,c,dc,cp,Gam,rho=C.find([a[:6]],N); n=5*N+1; ctr=[bx.p[v][0][0] for v in C.PV]; tiny={q:np.full_like(v,1e-13) for q,v in rho.items()}; Z=np.zeros(1); zero=np.zeros(n)
    top=[]
    def rat(o,qn,r,q,rem): return {**{k:float((np.abs(o[k]-r[k]).reshape(N,-1).max(1)/rem[k][0]).max()) for k in C.RN},'qd':float(abs(qn-q)/rem['qd'][0,0])}
    b0=C.Box(*[z for v in C.PV for z in (bx.p[v][0],Z)],N); C.RND[0]=True; _,inf=C.step(b0,c,dc,cp,tiny,Gam); C.RND[0]=False
    KE=inf['X']; R={v:KE[v].h[0].max() for v in C.EV}
    # (i): remove the kernel remainder share from rem to look at the discretisation alone
    rem={k:inf['rem'][k].copy() for k in C.KEYS}
    for k in C.RN: rem[k]=rem[k]-sum(inf['pd'][k].g.mag()[C.IX[v]]*KE[v].h for v in C.EV)
    rem['qd']=rem['qd']-sum(inf['qg'].mag()[C.IX[v]]*KE[v].h[:,:1] for v in C.EV)
    o,qn,st,r,q=ev(ctr,c,dc,cp,{v:0 for v in C.PV},zero,N,S,{}); top.append(max(rat(o,qn,r,q,rem).values()))
    # (iii) kernel remainders with the worst signs
    w={k:0 for k in C.KEYS}
    for k in C.KEYS:
        G=inf['pd'][k].g if k!='qd' else inf['qg']; er={v:np.repeat(np.sign(np.broadcast_to(C.mid(G)[C.IX[v]],(1,N))[0])*KE[v].h[0],S) for v in C.EV}
        o,qn,_,r,q=ev(ctr,c,dc,cp,{v:0 for v in C.PV},zero,N,S,er); w[k]=rat(o,qn,r,q,inf['rem'])[k]
    top.append(max(w.values()))
    for v in C.PV:
        if bx.p[v][1][0]<1e-9: continue
        bb=C.Box(*[z for u in C.PV for z in (bx.p[u][0],bx.p[u][1] if u==v else Z)],N); C.RND[0]=True; _,inn=C.step(bb,c,dc,cp,tiny,Gam); C.RND[0]=False; w={k:0 for k in C.KEYS}
        for s in (-1,1,-.5,.5):
            dp={u:(s*bx.p[u][1][0] if u==v else 0) for u in C.PV}; o,qn,_,r,q=ev([ctr[i]+dp[u] for i,u in enumerate(C.PV)],c,dc,cp,dp,zero,N,S,{}); z=rat(o,qn,r,q,inn['rem']); w={k:max(w[k],z[k]) for k in w}
        top.append(max(w.values()))
    # entrywise: derivative of the own map with respect to single cell rates, first moments J,K,T,U frozen
    C.RND[0]=True; _,inf=C.step(bx,c,dc,cp,rho,Gam); C.RND[0]=False; bad=cnt=0; rv=np.concatenate([rho[k][0] for k in C.KEYS]); worst=0
    bc=lambda z:(np.broadcast_to(z.l,(1,N))[0],np.broadcast_to(z.h,(1,N))[0])
    for t in range(3):
        D0=rng.uniform(-1,1,n)*rv; dp={u:rng.uniform(-1,1)*bx.p[u][1][0] for u in C.PV}; par=[ctr[i]+dp[u] for i,u in enumerate(C.PV)]; _,_,st,_,_=ev(par,c,dc,cp,dp,D0,N,1,{}); JF=st['RAW']
        for col in rng.choice(n,40,replace=False).tolist()+[n-1]:
            h=1e-4; X=[]
            for s in (2,1,-1,-2): D=D0.copy(); D[col]+=s*h; o,qn,_,_,_=ev(par,c,dc,cp,dp,D,N,1,{},JF); X.append(np.concatenate([o[k] for k in C.RN]+[[qn]]))
            g=(8*(X[1]-X[2])-(X[0]-X[3]))/12/h; j=col%N; w=C.RN[col//N] if col<n-1 else None
            for i,k in enumerate(C.RN):
                gi=g[i*N:(i+1)*N]
                if w is None: l,u=bc(inf['LO'][k]['qd'])
                else:
                    a1,a2=bc(inf['KL'][k][w]); b1,b2=bc(inf['KR'][k][w]); idx=np.arange(N); dy=bx.dy; l=np.where(idx>j,a1,b1)*dy; u=np.where(idx>j,a2,b2)*dy; l[j]=(a1[j]+b1[j])/2*dy; u[j]=(a2[j]+b2[j])/2*dy
                    if w in('d0','ds'): L=bc(inf['LO'][k][w]); l[j]+=L[0][j]; u[j]+=L[1][j]
                b=(gi<l-3e-10)|(gi>u+3e-10); bad+=b.sum(); cnt+=N
            if w is not None:
                T=inf['Tq'][w]; cnt+=1; ok=T.l.min()*bx.dy-3e-10<=g[-1]<=T.h.max()*bx.dy+3e-10; bad+=not ok
    # (v) the last step, (5), assembled again from the entries: K, LO, Tq, rem and Gamma
    dy=bx.dy; rr={k:np.broadcast_to(rho[k],(1,N if k!='qd' else 1))[0] for k in C.KEYS}; M=np.zeros((n,n)); e=np.zeros(n); idx=np.arange(N); low=idx[:,None]>idx[None,:]; dia=np.eye(N,dtype=bool)
    def md(z): l,u=bc(z); return (l+u)/2,(u-l)/2
    for i,k in enumerate(C.RN):
        si=slice(i*N,(i+1)*N); e[si]+=np.broadcast_to(inf['rem'][k],(1,N))[0]
        for j,w in enumerate(C.RN):
            (a1,da),(b1,db)=md(inf['KL'][k][w]),md(inf['KR'][k][w]); M[si,j*N:(j+1)*N]=np.where(low,a1[:,None],np.where(dia,((a1+b1)/2)[:,None],b1[:,None]))*dy
            e[si]+=np.where(low,da[:,None],np.where(dia,((da+db)/2)[:,None],db[:,None]))@rr[w]*dy+abs(a1-b1)*rr[w]*dy/2
            if w in ('d0','ds'): l,u=bc(inf['LO'][k][w]); e[si]+=np.maximum(abs(l),abs(u))*rr[w]
        l0,dl0=md(inf['LO'][k]['qd']); M[si,-1]=l0; e[si]+=dl0*rr['qd']
    e[-1]+=np.broadcast_to(inf['rem']['qd'],(1,1))[0,0]
    for j,w in enumerate(C.RN): t0,dt=md(inf['Tq'][w]); M[-1,j*N:(j+1)*N]=t0*dy; e[-1]+=dt@rr[w]*dy
    G=Gam[0]; mine=e+abs(G)@e+abs(M+G@M-G)@rv; C.RND[0]=True; im=C.image(bx,rho,inf['rem'],inf['KL'],inf['KR'],inf['LO'],inf['Tq'],Gam); C.RND[0]=False
    quo=np.concatenate([np.broadcast_to(im[k],(1,N if k!='qd' else 1))[0] for k in C.KEYS])/mine; same=quo.min()>1-1e-12 and quo.max()<1+1e-6
    # (vi) the kernel remainders used in the bound against the formulas of Lemma 2 at random points of the box, with osc G >= |G(q)-G(p)|
    small=9.
    for t in range(4):
        dp={u:rng.uniform(-1,1)*bx.p[u][1][0] for u in C.PV}; par=[ctr[i]+dp[u] for i,u in enumerate(C.PV)]; _,_,st,_,_=ev(par,c,dc,cp,dp,rng.uniform(-1,1,n)*rv,N,S,{}); y=(np.arange(N*S)+.5)*2/N/S; ep=par[0]; al1=st['P0']*own.AB(ep,y)[1]+st['P1']*own.AB(ep,y)[0]; ga1=st['Q0']*own.AB(ep,y)[1]+st['Q1']*own.AB(ep,y)[0]
        for fld,g0,g1,R in (('a',st['a0'],al1,st['RAW'][0]),('g',st['g0'],ga1,st['RAW'][1])):
            for tag,p,q_,Gp,Gq,I0 in (('m',st['sm'],st['s0'],0*y,g0,R[0]),('0',st['s0'],y,g0,g1,R[2])):
                l=q_-p; op,ox=1+ep*p,1+ep*(p+q_)/2; e3=.1875*ep**2; u2=(ep*l/ox/2)**2; cm=e3/op**2; b=cm**2*abs(I0)*l*l/(1-cm*l*l/2); th=((1+u2)/(1-u2)**2-1-3*u2)/6; T=abs(Gq-Gp)*l/4*e3*l*l
                for v,val in (('p',e3*T/op**4+b/2),('q',e3*T/ox**4+b/2),('w',e3*l*(th/ox**2*abs(I0)+T/(op**3*ox))+b*l/6)): small=min(small,float((np.repeat(np.broadcast_to(inf['X'][v+tag+fld].h,(1,N))[0],S)/val).min()))
    ok=max(top)<1 and bad==0 and same and small>=1; good&=ok; print('%s parts of the bound, tile eps %.4f..%.4f, m %.3f..%.3f: TEST, largest (value)/(bound): cells %.2f, kernel remainders %.3f, single parameters %.2f; %d entries of the matrices, %d outside; last step assembled again: quotient %.9f..%.9f; kernel remainders (used)/(Lemma 2) at least %.3f'%('PASS' if ok else 'FAIL',*a[:4],top[0],top[1],max(top[2:]),cnt,int(bad),quo.min(),quo.max(),small),flush=True)
sys.exit(not good)
