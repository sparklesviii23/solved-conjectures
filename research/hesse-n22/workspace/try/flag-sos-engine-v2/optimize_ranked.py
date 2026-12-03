"""Numerical multiplier proposals for the exact grouped certificate."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from ranked_gain import constants,coeff,verify,F
root=Path(__file__).resolve().parent
def proposal(v,q,steps=30):
    w,u,A,B=map(float,constants());R=3/(1-v)-2
    rows=[];base=[];terms=[]
    for k in range(9):
        z=np.linspace(max(0,1-(9-k)/3),min(1,k/3),501)
        p=z/k if k else z*0;r=(1-z)/(9-k) if k<9 else z*0
        s=1+(R-1)*z
        g=(w-v+3*u*v*(z*p+(1-z)*r))*s+v*(R*z*(A*p*p+B*p)+(1-z)*(A*r*r+B*r))
        # variables eps,L are scaled by 1000 for optimization
        S=[];H=[]
        for vec in np.eye(19):
            sl,bias=coeff(k,v,q,vec[0],vec[1:10],vec[10:]);S.append(sl);H.append(bias)
        S=np.array(S).T;H=np.array(H)
        mat=np.outer(np.ones(len(z)),H)+3*(np.outer(p,S[:k].sum(0))+np.outer(r,S[k:].sum(0)))
        rows.append(mat);base.append(1000*g)
        dh=S[:k]-S[:k].sum(0)/max(1,k);dl=S[k:]-S[k:].sum(0)/max(1,9-k)
        terms.append((dh.T@dh,dl.T@dl,9/(4000*v*(R*(B+2*A*p)+3*u*s)),9/(4000*v*(B+2*A*r+3*u*s))))
    M=np.concatenate(rows);b=np.concatenate(base)
    ineq=np.c_[np.diff(np.eye(10),axis=0),np.zeros((9,10))]
    x=np.zeros(19)
    for _ in range(steps):
        g=[];val=[]
        for H,L,h,l in terms:
            g.extend(2*(np.outer(h,H@x)+np.outer(l,L@x)))
            val.extend(h*(x@H@x)+l*(x@L@x))
        grad=np.array(g);val=np.array(val)
        U=np.c_[M+grad,np.ones(len(M))]
        sol=linprog([0]*19+[-1],A_ub=np.vstack((U,ineq)),b_ub=np.r_[b-val+grad@x,np.zeros(9)],bounds=[(0,15)]*19+[(None,None)],method='highs')
        if not sol.success:raise ValueError(sol.message)
        y=sol.x[:19]
        if np.max(abs(y-x))<1e-7:break
        x=y
    return [F(round(float(a)*1e9),10**12) for a in y],sol.x[-1]
def run():
    best=F('.67058605514')
    for q in [.4,.36,.44,.33,.31,.35,.37,.39,.42,.46,.5,.55,.6,.7,.8,1.]:
        lo=float(best);hi=.6712
        for _ in range(20):
            v=round((hi+lo)/2,11)
            vec,score=proposal(v,q,8)
            if score<0:hi=v;continue
            try:verify(F(str(v)),F(str(q)),vec[0],vec[1:10],vec[10:])
            except AssertionError:hi=v;continue
            lo=v
            if F(str(v))>best:
                best=F(str(v));(root/'ranked_gain.json').write_text(json.dumps(dict(v=str(v),q=str(q),eps=str(vec[0]),L=list(map(str,vec[1:10])),M=list(map(str,vec[10:]))),indent=2))
        print(q,float(best),flush=True)
if __name__=='__main__':run()
