"""Conic adversaries against a quadratic sufficient inequality, at fixed rays."""
from responses import *
def main():
    q=json.loads((ROOT/'quadratic-test.json').read_text())
    out=[]
    for kind,row in q.items():
        c=row['geometry'];r=unpack(c['r']);w=np.array(c['weights']);fc,meta,_,_=geometry(r)
        wt=np.array([np.prod(w[list(T)])*abs(np.linalg.det(r[list(T)].T))**2 for T in TS]);wt/=wt.sum()
        incidence=np.array([sum(v for v,T in zip(wt,TS) if i in T) for i in range(7)])
        v=cp.Variable((7,4));vec=cp.reshape(v,(28,),order='C');con=[cp.SOC(v[:,0],v[:,1:],axis=1)]
        den=np.zeros((len(fc),28))
        for j,(t,k,a,b) in enumerate(meta):
            den[j,4*TS[t][a]]=den[j,4*TS[t][b]]=2
        if kind=='weighted':
            scale=np.repeat(np.divide(1,incidence,out=np.zeros(7),where=incidence>0),4)
            for j,(t,k,a,b) in enumerate(meta):
                mul=wt[t]*scale;fc[j]*=mul;den[j]*=mul
            for i in np.flatnonzero(incidence==0):con.append(v[i]==0)
            s=cp.Variable(35);rhs=s[np.repeat(np.arange(35),12)];obj=cp.sum(s);con.append(cp.sum(v[:,0])/6==1)
        else:
            s=cp.Variable();rhs=s;obj=s;con.append(2*cp.sum(v[:,0])==1)
        h=rhs-(fc[:,0]-fc[:,3])@vec;dm=den@vec
        con.append(cp.norm(cp.vstack([2*(fc[:,1]@vec),2*(fc[:,2]@vec),h-dm]),axis=0)<=h+dm)
        prob=cp.Problem(cp.Minimize(obj),con);prob.solve(solver='CLARABEL')
        y=np.array(v.value)
        if kind=='weighted':y=np.divide(y,incidence[:,None],out=np.zeros_like(y),where=incidence[:,None]>0)
        # Reconstruct a bona fide PSD test cost independently of cone residuals.
        y[:,0]=np.maximum(y[:,0],np.linalg.norm(y[:,1:],axis=1));y/=2*y[:,0].sum()
        M,_,_,_=geometry(r);field=M@y.ravel()
        d=np.array([2*(y[TS[t][a],0]+y[TS[t][b],0]) for t,k,a,b in meta])
        vals=field[:,0]-field[:,3]+np.divide(field[:,1]**2+field[:,2]**2,d,out=np.zeros_like(d),where=d>0)
        exact=field[:,0]+np.linalg.norm(field[:,1:],axis=1)
        fn=lambda u: u.max() if kind=='max' else wt@u.reshape(35,12).max(1)/(wt@np.array([sum(2*y[i,0] for i in T)/12 for T in TS]))
        out.append(dict(kind=kind,name=row['name'],status=prob.status,quadratic=fn(vals),G1=fn(exact),cost=y.tolist()))
    (ROOT/'quadratic-opt.json').write_text(json.dumps(out,indent=2))
    print([(a['kind'],a['quadratic'],a['G1']) for a in out])
if __name__=='__main__':main()
