"""Independent Givens best responses and fixed-geometry conic cost minimization."""
from seeds import *
from lock import perp_basis,Lock
from itertools import combinations
import cvxpy as cp
P=np.array([np.eye(2),[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
TS=list(combinations(range(7),3))
def geometry(r):
    V=[perp_basis(z) for z in r];J=[v@P@v.conj().T for v in V]
    F=[];bases=[];metadata=[]
    for j,T in enumerate(TS):
        a,b,v=np.linalg.svd(r[list(T)].T);start=[a@v]
        for k in range(3):
            i=(k+1)%3;h=(k+2)%3;plane=V[T[k]];M=plane.conj().T@r[[T[i],T[h]]].T
            Q,s,hv=np.linalg.svd(M/np.maximum(np.linalg.norm(M,axis=0),1e-14))
            U=np.empty((3,3),complex);U[:,k]=r[T[k]];U[:,[i,h]]=plane@Q@hv;start.append(U)
        for k,U in enumerate(start):
            for a,b in combinations(range(3),2):
                c=3-a-b;X=np.zeros((4,7,4))
                for h,i in enumerate(T):
                    M=U.conj().T@J[i]@U
                    X[0,i,0]=1/6
                    if h==c:X[0,i]-=M[:,c,c].real
                    else:
                        sg=1 if h==a else -1
                        X[0,i]-=(M[:,a,a]+M[:,b,b]).real/2
                        X[1,i]=sg*M[:,a,b].real;X[2,i]=sg*M[:,a,b].imag
                        X[3,i]=sg*(M[:,a,a]-M[:,b,b]).real/2
                F.append(X.reshape(4,28));metadata.append((j,k,a,b));bases.append(U)
    return np.array(F),metadata,bases,V
def run():
    cloud=json.loads((ROOT/'saved-gpu.json').read_text())['rows'];raw=json.loads((ROOT/'saved-costs.json').read_text())
    hard=json.loads((ROOT/'gpu-result.json').read_text())['hard']
    data={c['name']:c for c in raw}
    for h in hard:
        for t in ('cost','weighted_cost'):data['polish '+t+' '+h['name']]=h['geometry']
    picks=[min(cloud,key=lambda row:row['refined'][q]) for q in ('pay','weighted_margin')]
    out=[]
    for row in picks:
        c=data[row['name']];r=unpack(c['r']);w=np.array(c['weights']);F,meta,bases,V=geometry(r)
        wt=np.array([np.prod(w[list(T)])*abs(np.linalg.det(r[list(T)].T))**2 for T in TS]);wt/=wt.sum()
        v=Lock(7).best(r,.75,.95,17)[0]
        record=dict(name=row['name'],unrestricted=v)
        for which in ('max','weighted'):
            y=np.array(row['refined']['cost' if which=='max' else 'weighted_cost']);field=F@y.ravel()
            vals=field[:,0]+np.linalg.norm(field[:,1:],axis=-1);j=int(np.argmax(vals));jT,k,a,b=meta[j];T=TS[jT]
            Y=[vv@np.einsum('k,kmn->mn',yy,P)@vv.conj().T for vv,yy in zip(V,y)]
            U=bases[j].copy();W=U[:,[a,b]];l,E=np.linalg.eigh(W.conj().T@(Y[T[a]]-Y[T[b]])@W);U[:,[a,b]]=W@E
            direct=sum((np.trace(Y[i])/12-np.vdot(U[:,s],Y[i]@U[:,s])).real for s,i in enumerate(T))
            score=(vals.max() if which=='max' else wt@vals.reshape(35,12).max(1)/(wt@np.array([sum(2*y[i,0] for i in t)/12 for t in TS])))
            assert abs(direct-max(vals))<1e-9 and abs(score-row['refined']['pay' if which=='max' else 'weighted_margin'])<1e-8
            fc=F.copy();yvar=cp.Variable((7,4));vec=cp.reshape(yvar,(28,),order='C')
            con=[cp.SOC(yvar[:,0],yvar[:,1:],axis=1)]
            if which=='max':
                s=cp.Variable();rhs=s;obj=s;con+=[2*cp.sum(yvar[:,0])==1]
            else:
                incidence=np.array([sum(ww for ww,T in zip(wt,TS) if i in T) for i in range(7)])
                for j0 in range(len(fc)):
                    weight=wt[meta[j0][0]];fc[j0]*=np.repeat(np.divide(weight,incidence,out=np.zeros(7),where=incidence>0),4)
                for i in np.flatnonzero(incidence==0):con.append(yvar[i]==0)
                s=cp.Variable(35);rhs=s[np.repeat(np.arange(35),12)];obj=cp.sum(s);con.append(cp.sum(yvar[:,0])/6==1)
            coords=[fc[:,h]@vec for h in range(4)]
            con.append(cp.norm(cp.vstack(coords[1:]),axis=0)<=rhs-coords[0])
            prog=cp.Problem(cp.Minimize(obj),con);prog.solve(solver='CLARABEL')
            record[which]=dict(socp=prog.value,status=prog.status,gpu=score,best_response_pay=direct,triple=T,start=k,axes=[a,b],
                               basis=pack(U),cost=y.tolist(),trace_range=[2*y[:,0].min(),2*y[:,0].max()],
                               anisotropy=(np.linalg.norm(y[:,1:],axis=1)/np.maximum(y[:,0],1e-18)).tolist())
        out.append(record)
    (ROOT/'active-responses.json').write_text(json.dumps(out,indent=2))
    print([(a['name'],a['max']['socp'],a['weighted']['socp']) for a in out])
if __name__=='__main__':run()
