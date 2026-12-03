"""Propose rank-tilt parameters on a trace-ratio interval using a cone program."""
import cvxpy as cp
import numpy as np
from purity_ratio import constants,vertices,raw,check_leaf,verify,F
from pathlib import Path
import json,sys
root=Path(__file__).resolve().parent
def propose(vv,lower,upper,al,ah,lm,sub=100):
    v=float(vv);w,u,A,B=map(float,constants())
    cases=list(vertices(vv,lower,upper));nc=len(cases)
    e=cp.Variable(nonneg=True);L=cp.Variable(9);D=cp.Variable(9);H=cp.Variable(9)
    tau=cp.Variable(nc,nonneg=True);sl=cp.Variable((nc,9));margin=cp.Variable()
    x=e-L;con=[x>=0,L>=0,D>=x,H>=x,L[0]==e,D[0]==0,H[0]==0,e<=20]
    for j in range(1,9):
        con.append(cp.SOC(D[j]+H[j]-2*x[j],cp.hstack([2*x[j],D[j]-H[j]])))
    for n,(M,k,t) in enumerate(cases):
        M=float(M)
        z=np.linspace(max(0,1-(9-k)/3),min(1,k/3),sub+1) if k else np.array([0.])
        p=z/k if k else 0;r=(1-z)/(9-k);s=1+(M-1)*z
        G=(w-v+3*u*v*(z*p+(1-z)*r))*s+v*(M*z*(A*p*p+B*p)+(1-z)*(A*r*r+B*r))
        for j in range(9):
            base,edge=raw(v,M,k,t,j,e,L,D,H,float(lm),float(ah))
            con.append(sl[n,j]>=base+edge-tau[n])
            if j:con.append(sl[n,j]>=base)
        a=cp.sum(sl[n,:k])/k if k else 0;b=cp.sum(sl[n,k:])/(9-k)
        vh=cp.sum_squares(sl[n,:k]-a) if k else 0;vl=cp.sum_squares(sl[n,k:]-b)
        loss=cp.multiply(9/(4000*v*(M*(B+2*A*p)+3*u*s)),vh)+cp.multiply(9/(4000*v*(B+2*A*r+3*u*s)),vl)
        con.append(1000*G>=margin+tau[n]-e*(1+float(lm*(al*al+(1-al)**2)))+3*(cp.multiply(z,a)+cp.multiply(1-z,b))+loss)
    cp.Problem(cp.Maximize(margin),con).solve(solver='CLARABEL')
    rnd=lambda thing:F(round(float(thing)*1e9),10**12)
    ep=rnd(e.value);ls=[max(F(0),min(ep,rnd(l))) for l in L.value];ls[0]=ep
    delta=F(1,10**10);ds=[F(0)];hs=[F(0)]
    for j in range(1,9):
        xx=ep-ls[j];dd=max(rnd(D.value[j])+delta,xx+delta)
        ds.append(dd);hs.append(max(rnd(H.value[j])+delta,xx+xx**2/(dd-xx)))
    caps=[max(F(0),rnd(y)) for y in tau.value];rows=[]
    for n,(M,k,t) in enumerate(cases):
        row=[]
        for j in range(9):
            base,edge=raw(vv,M,k,t,j,ep,ls,ds,hs,lm,ah)
            row.append(str(max(base+(edge-caps[n] if j==0 else max(0,edge-caps[n])),rnd(sl.value[n,j])+delta)))
        rows.append(row)
    return dict([('lambda',str(lm))],left=str(lower),right=str(upper),eps=str(ep),L=list(map(str,ls)),D=list(map(str,ds)),H=list(map(str,hs)),caps=list(map(str,caps)),slopes=rows),margin.value
def run(v,maxdepth):
    R=3/(1-v)-2
    def walk(l,h,a,b,n):
        for lm in [1/R,F(0)]:
            try:d,m=propose(v,l,h,a,b,lm,68)
            except cp.error.SolverError:
                try:d,m=propose(v,l,h,a,b,lm,45)
                except cp.error.SolverError:continue
            try:check_leaf(v,l,h,a,b,d)
            except AssertionError:pass
            else:
                print('closed',n,*(round(float(x),4) for x in [l,h,a,b,lm]),flush=True)
                return d
        print('split',n,*(round(float(x),4) for x in [l,h,a,b]),flush=True)
        if n>=maxdepth:raise AssertionError
        if n in (1,3,6):
            z=(a+b)/2
            return dict(split=['eig',str(z)],left=walk(l,h,a,z,n+1),right=walk(l,h,z,b,n+1))
        z=(l+h)/2
        return dict(split=['M',str(z)],left=walk(l,z,a,b,n+1),right=walk(z,h,a,b,n+1))
    try:tree=walk(F(1),R,F(1,2),F(1),0)
    except AssertionError:return
    obj=dict(v=str(v),tree=tree)
    print('PASS',v,verify(obj)[0],flush=True)
    (root/('purity_'+str(v.numerator)+'_'+str(v.denominator)+'.json')).write_text(json.dumps(obj,separators=(',',':')))
if __name__=='__main__':run(F(sys.argv[1]),int(sys.argv[2]))
