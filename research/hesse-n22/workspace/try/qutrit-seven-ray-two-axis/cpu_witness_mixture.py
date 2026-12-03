"""Fit an all-cost anchored rotation mixture with fixed rescued determinant-volume masses."""
from cpu_weighted import *
import cvxpy as cp
def main():
    o=json.loads((HERE/'cpu_witness.json').read_text());z=np.array(o['rays']);r=z[:,:,0]+1j*z[:,:,1];r=r/np.linalg.norm(r,axis=1,keepdims=True)
    record=o['weights'][1];w=np.array(record['integers']);w=w/w.sum();active=np.flatnonzero(w);keys=[];ts=[t for t in T if np.prod(w[t])>0]
    m=np.array([np.prod(w[t])*abs(np.linalg.det(r[t]))**2 for t in ts]);m/=m.sum()
    Q=I3-r[:,:,None]*r.conj()[:,None,:];V=planes(r);BB=np.array([v@P[1:]@v.conj().T for v in V])
    for t in ts:
        for i in t:keys.append((i,*[j for j in t if i!=j]))
    v=cp.Variable((len(keys),4));s=cp.Variable()
    cons=[cp.SOC(v[:,0],v[:,1:],axis=1),cp.sum(cp.reshape(v[:,0],(len(ts),3),order='C'),axis=1)==m]
    ef=[cp.Constant(np.zeros((3,3),complex)) for i in range(7)]
    for g,(i,j,k) in enumerate(keys):
        ef[i]=ef[i]+v[g,0]*(I3-Q[i])
        X=sum(v[g,p+1]*BB[i,p] for p in range(3))
        ef[j]=ef[j]+(v[g,0]*Q[i]+X)/2;ef[k]=ef[k]+(v[g,0]*Q[i]-X)/2
    for i in active:
        H=cp.real(cp.trace(ef[i]))*np.eye(2)/12-V[i].conj().T@ef[i]@V[i]
        cons.append(H-s*np.eye(2)>>0)
    problem=cp.Problem(cp.Maximize(s),cons);problem.solve(solver='CLARABEL')
    assert s.value>0
    data=[];grid=o['grid']
    for ix,t in enumerate(ts):
        for k in range(3):
            g=ix*3+k;i,j,l=keys[g];a,b=v.value[g,0],v.value[g,1:]
            if a<max(1e-15,1e-7*m[ix]):continue
            val=round(a/m[ix]*grid)
            if val<=0:continue
            X=(Q[i]+.9999/max(a,np.linalg.norm(b))*np.einsum('k,kij->ij',b,BB[i]))/2
            data.append(dict(labels=[int(i),int(j),int(l)],a=val,m=np.stack([np.rint(grid*X.real),np.rint(grid*X.imag)],axis=-1).astype('int64').tolist()))
    o['mixture']=data;(HERE/'cpu_witness.json').write_text(json.dumps(o,separators=(',',':')))
    print('float weighted fixed-mass solution',s.value,'blocks',len(data))
if __name__=='__main__':main()
