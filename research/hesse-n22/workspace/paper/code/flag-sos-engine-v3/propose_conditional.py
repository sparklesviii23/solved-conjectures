"""Propose rank-tilt parameters on a trace-ratio interval using a cone program."""
import cvxpy as cp
import numpy as np
from conditional_proof import constants,vertices,raw,check_leaf,verify,F,zdomain
from pathlib import Path
import json,sys
root=Path(__file__).resolve().parent
def propose(vv,lower,upper,lo,hi,sub=100):
    v=float(vv);w,u,A,B=map(float,constants())
    cases=list(vertices(vv,lower,upper));nc=len(cases)
    e=cp.Variable(nonneg=True);L=cp.Variable(9);D=cp.Variable(9);H=cp.Variable(9)
    tau=cp.Variable(nc,nonneg=True);sl=cp.Variable((nc,9));margin=cp.Variable()
    gamma=cp.Variable(nc);benefit=cp.Variable(nc)
    x=e-L;con=[x>=0,L>=0,D>=x,H>=x,L[0]==e,D[0]==0,H[0]==0,e<=20]
    con.extend([gamma<=.49999*v*B*1000,gamma>=-300.,benefit<=float(lo)*gamma,benefit<=float(hi)*gamma])
    for j in range(1,9):
        con.append(cp.SOC(D[j]+H[j]-2*x[j],cp.hstack([2*x[j],D[j]-H[j]])))
    for n,(M,k,t) in enumerate(cases):
        M=float(M)
        z=np.linspace(*map(float,zdomain(k,hi)),sub+1) if k else np.array([0.])
        p=z/k if k else 0;r=(1-z)/(9-k);s=1+(M-1)*z
        G=(w-v+3*u*v*(z*p+(1-z)*r))*s+v*(M*z*(A*p*p+B*p)+(1-z)*(A*r*r+B*r))
        for j in range(9):
            base,edge=raw(v,M,k,t,j,e,L,D,H)
            con.append(sl[n,j]>=base+edge-tau[n])
            if j:con.append(sl[n,j]>=base)
        a=cp.sum(sl[n,:k])/k if k else 0;b=cp.sum(sl[n,k:])/(9-k)
        vh=cp.sum_squares(sl[n,:k]-a) if k else 0;vl=cp.sum_squares(sl[n,k:]-b)
        loss=cp.multiply(9/(4000*v*(M*(B+2*A*p)+3*u*s-B/2)),vh)+cp.multiply(9/(4000*v*(B+2*A*r+3*u*s-B/2)),vl)
        con.append(1000*G+benefit[n]-cp.multiply(z*p+(1-z)*r,gamma[n])>=margin+tau[n]-e+3*(cp.multiply(z,a)+cp.multiply(1-z,b))+loss)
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
            base,edge=raw(vv,M,k,t,j,ep,ls,ds,hs)
            row.append(str(max(base+(edge-caps[n] if j==0 else max(0,edge-caps[n])),rnd(sl.value[n,j])+delta)))
        rows.append(row)
    return dict(left=str(lower),right=str(upper),eps=str(ep),L=list(map(str,ls)),D=list(map(str,ds)),H=list(map(str,hs)),caps=list(map(str,caps)),slopes=rows,gamma=list(map(str,[rnd(a) for a in gamma.value]))),margin.value
def run(v,maxdepth):
    R=3/(1-v)-2
    def walk(l,h,a,b,n,force=False):
        leaf,margin=propose(v,l,h,a,b)
        try:check_leaf(v,l,h,a,b,leaf)
        except AssertionError:
            print('open',n,*(round(float(x),5) for x in (l,h,a,b)),margin,flush=True)
            if n>=maxdepth:raise
            if n==0 or (n%2==1 and (h-l)/(R-1)>F(1,32)):
                t=(l+h)/2
                return dict(split=['M',str(t)],left=walk(l,t,a,b,n+1),right=walk(t,h,a,b,n+1))
            # Concentrate initial subdivisions near the low E[p] region.
            t=a+(b-a)/(4 if b==F(1,3) else 2)
            return dict(split=['mean_p',str(t)],left=walk(l,h,a,t,n+1),right=walk(l,h,t,b,n+1))
        print('closed',n,*(round(float(x),4) for x in (l,h,a,b)),flush=True)
        return leaf
    try:tree=walk(F(1),R,F(1,9),F(1,3),0)
    except AssertionError:return False
    obj=dict(v=str(v),tree=tree);print('PASS',float(v),verify(obj)[0],flush=True)
    (root/('conditional_'+str(v.numerator)+'_'+str(v.denominator)+'.json')).write_text(json.dumps(obj,separators=(',',':')))
    return True
if __name__=='__main__':run(F(sys.argv[1]),int(sys.argv[2]))
