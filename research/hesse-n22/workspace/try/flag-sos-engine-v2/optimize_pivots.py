"""Numerical proposals only; ordered_pivots.py certifies after rationalization."""
import json
import cvxpy as cp
import numpy as np
from pathlib import Path
from ordered_pivots import verify,F,constants
root=Path(__file__).resolve().parent
def search(v,sub=80):
    w,u,A,B=map(float,constants());R=3/(1-v)-2;K=(2+v)/3
    e=cp.Variable(nonneg=True)
    L=cp.Variable(9);D=cp.Variable(9);H=cp.Variable(9);tau=cp.Variable(10,nonneg=True)
    slopes=cp.Variable((10,9));margin=cp.Variable()
    x=e-L
    con=[x>=0,L>=0,L[0]==e,D[0]==0,H[0]==0,e<=10,D>=x,H>=x]
    for j in range(1,9):
        con.append(cp.SOC(D[j]+H[j]-2*x[j],cp.hstack([2*x[j],D[j]-H[j]])))
    for branch in range(10):
        k=branch%9
        z=np.linspace(max(0,1-(9-k)/3),min(1,k/3),sub+1)
        p=z/k if k else 0;r=(1-z)/(9-k);s=1+(R-1)*z
        g=(w-v+3*u*v*(z*p+(1-z)*r))*s+v*(R*z*(A*p*p+B*p)+(1-z)*(A*r*r+B*r))
        for j in range(9):
            raw=0 if j==8 else (-v*D[j] if j<k else v*L[j]) if k else v*(L[j]+D[j])
            extra=0 if j==8 else (K*(R-1)*D[j] if j<k else 0) if k else v*H[j]
            if not k:
                if branch==0:
                    raw=0 if j in (0,8) else v*(L[j]+D[j]);extra=0
                else:
                    raw=0 if j==8 else v*L[j];extra=0 if j in (0,8) else v*(D[j]+H[j])
            con.append(slopes[branch,j]>=raw+extra-tau[branch])
            if j:con.append(slopes[branch,j]>=raw)
        a=cp.sum(slopes[branch,:k])/k if k else 0;b=cp.sum(slopes[branch,k:])/(9-k)
        vh=cp.sum_squares(slopes[branch,:k]-a) if k else 0
        vl=cp.sum_squares(slopes[branch,k:]-b)
        loss=cp.multiply(9/(4000*v*(R*(B+2*A*p)+3*u*s)),vh)+cp.multiply(9/(4000*v*(B+2*A*r+3*u*s)),vl)
        con.append(1000*g>=margin+tau[branch]-e+3*(cp.multiply(z,a)+cp.multiply(1-z,b))+loss)
    prob=cp.Problem(cp.Maximize(margin),con)
    prob.solve(solver='CLARABEL',tol_gap_abs=1e-10,tol_feas=1e-10)
    rnd=lambda x:F(round(float(x)*1e10),10**13)
    ep=rnd(e.value);ls=[max(F(0),min(ep,rnd(l))) for l in L.value];ls[0]=ep
    delta=F(1,10**10);ds=[];hs=[]
    for j in range(9):
        xx=ep-ls[j]
        if j==0:ds.append(F(0));hs.append(F(0));continue
        dd=max(rnd(D.value[j])+delta,xx+delta)
        ds.append(dd);hs.append(max(rnd(H.value[j])+delta,xx+xx**2/(dd-xx)))
    ts=[max(F(0),rnd(y)) for y in tau.value]
    vv=F(str(v));RR=3/(1-vv)-2;KK=(2+vv)/3
    slopes_out=[]
    for branch in range(10):
        k=branch%9
        row=[]
        for j in range(9):
            raw=0 if j==8 else (-vv*ds[j] if j<k else vv*ls[j]) if k else vv*(ls[j]+ds[j])
            extra=0 if j==8 else (KK*(RR-1)*ds[j] if j<k else 0) if k else vv*hs[j]
            if not k:
                if branch==0:
                    raw=0 if j in (0,8) else vv*(ls[j]+ds[j]);extra=0
                else:
                    raw=0 if j==8 else vv*ls[j];extra=0 if j in (0,8) else vv*(ds[j]+hs[j])
            row.append(str(max(raw+(extra-ts[branch] if j==0 else max(0,extra-ts[branch])),rnd(slopes.value[branch,j])+delta)))
        slopes_out.append(row)
    d=dict(v=str(v),eps=str(ep),L=list(map(str,ls)),D=list(map(str,ds)),H=list(map(str,hs)),tau=list(map(str,ts)),slopes=slopes_out)
    return d,margin.value
if __name__=='__main__':
    a,b=.67072126519,.672
    for _ in range(24):
        v=round((a+b)/2,11)
        d,m=search(v,270)
        try:verify(d)
        except AssertionError:b=v
        else:
            a=v;(root/'ordered_pivots.json').write_text(json.dumps(d,indent=2))
        print(v,m,a,b,flush=True)
