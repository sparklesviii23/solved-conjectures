from rules import *
def polish(r,w,initial,envelope=False):
    h,tr,keys,_,d,V=build(r,True);tri=np.array(T);p=w[tri].prod(1)*d;p/=p.sum();ids=[T.index(tuple(sorted(key))) for key in keys]
    # At fixed traces the minimization of weighted payoff is a convex SOCP/SDP.
    s=cp.Parameter(7,nonneg=True);weights=cp.Parameter(35,nonneg=True)
    y=cp.Variable((7,3));vec=cp.hstack((cp.reshape(s,(7,1),order='C'),y));B=h.reshape(28,-1).T@cp.reshape(vec,28,order='C');M=[]
    for j in range(7):
        a,b,c=y[j,0],y[j,1],y[j,2]
        M.append(V[j]@cp.bmat([[s[j]+c,a+1j*b],[a-1j*b,s[j]-c]])@V[j].conj().T/2)
    cons=[cp.SOC(s,y,axis=1)]
    for i,j in pairs:cons.append((10*s[i]-s[j])*I/12-(M[i]-M[j])>>0)
    G=cp.reshape(B[35:],(len(keys),4),order='C')
    polar=weights@B[:35]
    anchor=weights[ids]@(G[:,0]-cp.norm(G[:,1:],axis=1))/3
    loss=cp.minimum(polar,anchor) if envelope else polar+anchor
    prob=cp.Problem(cp.Maximize(loss),cons)
    best=5;record=None
    for target in [np.ones(7)/7,np.array(initial)[:,0]]:
        s.value=target;weights.value=p*target[tri].sum(1)
        prob.solve(solver='CLARABEL')
        if y.value is None:continue
        dirs=y.value;dirs=dirs*np.minimum(1,target/np.maximum(np.linalg.norm(dirs,axis=1),1e-20))[:,None]
        Y=feasible(np.c_[target,dirs][None],V);score=costs(r,h,p,keys,Y)[0]
        if envelope:
            st=Y[0,:,0][tri].sum(1);mu=p*st;F=np.einsum('iz,izn->n',Y[0],h)
            G0=F[35:].reshape(-1,4)
            score=max(1-3*(mu@F[:35])/(mu@st),1-3*(mu[ids]@(G0[:,0]-np.linalg.norm(G0[:,1:],axis=1)))/(mu[ids]@st[ids]))
        if score<best:best=score;record=Y[0].tolist()
    return best,record
if __name__=='__main__':
    data=list(map(json.loads,open('rules.jsonl')));chosen=[v for v in data if v['name'].startswith('boundary-')];chosen.sort(key=lambda t:t['C'])
    out=[]
    for obj in chosen[:5]+[min(data[:220],key=lambda t:t['C'])]:
        name=obj['name']
        if name.startswith('boundary-'):r,w,_=boundary(int(name.split('-')[-1]))
        else:r=unit(saved()[name]['r']);w=np.array(obj['w'])
        score,y=polish(r,w,obj['y']);out.append(dict(name=name,v=score,y=y));print(name,score,flush=True)
    open('polish.json','w').write(json.dumps(out))
