"""Propose lower certificates; only replay.py and its dependencies are trusted."""
from search import np,out,outer,traces,itertools,sample,sys,json,cp
import gzip
D=10**15
def pack(M):
    return np.stack([np.rint(M.real*D),np.rint(M.imag*D)],axis=-1).astype(np.int64).tolist()
def power(H,p):
    s,U=np.linalg.eigh(H)
    return (U*(np.maximum(0,s)**p))@U.conj().T
def make(f,A,name):
    n,d=f.shape;w=np.sqrt(2/3) if d==3 else .67058554076
    h=w/(d-2);l=(1-w)/(d-1)
    c=(abs(f)**2).sum(axis=1);P=outer(f)/c[:,None,None];Q=np.eye(d)-P;s=traces(A)
    # Represent the exact data by Parseval normalization and positive contact projection.
    row=dict(name=name,f=pack(f),cost_factors=pack(np.array([power(B,.5) for B in A])))
    SA=sum(c[:,None,None]*A);K=power(SA,-.5);X=K@(c[:,None,None]*A)@K
    row['K']=pack(K)
    vals=[];aux=[]
    target=.72049 if d==3 else .49021
    for i in range(n):
        U=np.linalg.eigh(Q[i])[1][:,1:];B=U.conj().T@A@U;b=traces(B);V=U.conj().T@X@U
        vals.append(1-d*((h+l)*b@traces(V)-h*np.einsum('nij,nji',B,V).real)/(s[i]+s@traces(V)))
        gain=(1-target)/d*s[:,None,None]*np.eye(d-1)+h*B-(h+l)*b[:,None,None]*np.eye(d-1)
        for j,k in itertools.combinations(range(n),2):
            ev,evec=np.linalg.eigh(gain[j]-gain[k]);E=evec[:,ev>0];E=E@E.conj().T
            sc=(1-target)*s[i]/d+np.trace(gain[k]+(gain[j]-gain[k])@E).real
            if not aux or sc>aux[0]:
                aux=(sc,i,j,k,U@E@U.conj().T)
    row['white_pivot']=int(np.argmax(vals));row['white_claim']=float(max(vals))
    white_trial=.55903 if d==3 else .38413
    if max(vals)<=white_trial+1e-5:
        ev,U=np.linalg.eigh(A);R=outer(U[:,:,-1])
        K2=power(sum(c[:,None,None]*R),-.5);XR=K2@(c[:,None,None]*R)@K2
        vals2=[]
        for i in range(n):
            T=np.linalg.eigh(Q[i])[1][:,1:];Bc=T.conj().T@A@T;V=T.conj().T@XR@T;m=traces(V)
            vals2.append(1-d*((h+l)*traces(Bc)@m-h*np.einsum('nij,nji',Bc,V).real)/(s[i]+s@m))
        assert max(vals2)>white_trial+1e-6,(name,max(vals),max(vals2))
        row['Rcert']=[pack(U),np.rint(ev*D).astype(np.int64).tolist(),pack(K2),int(np.argmax(vals2))]
    if aux[0]>2e-5:
        _,i,j,k,F=aux;row['aux']=[i,j,k,pack(F)]
    elif max(vals)>target+2e-5:row['aux']='white'
    else:
        for i in range(n):
            Z=[cp.Variable((d,d),hermitian=True) for _ in range(n)]
            B=Q[i]@A@Q[i];b=traces(B)
            H=((1-target)/d*s-(h+l)*b)[:,None,None]*Q[i]+h*B
            prob=cp.Problem(cp.Maximize(sum(cp.real(cp.trace(g@z)) for g,z in zip(H,Z))),[sum(Z)==np.eye(d)]+[z>>0 for z in Z])
            prob.solve(solver='CLARABEL',max_threads=1)
            if prob.value+(1-target)/d*s[i]>2e-5:
                row['aux']=[i,pack(np.array([power(z.value,.5) for z in Z]))];break
        assert 'aux' in row,(d,name)
    # Choose the best ordinary frame-polar support at the target.
    trial=.76744 if d==3 else .77342;best=-100
    for inds in itertools.combinations(range(n),d):
        T=f[list(inds)].T;u,sv,vh=np.linalg.svd(T)
        if sv[-1]<.015:continue
        U=u@vh;G=(1-trial)/d*s-np.einsum('ki,nkl,li->in',U.conj(),A,U).real
        sc=G.max(axis=1).sum()
        if sc>best:
            best=sc;row['polar']=[list(inds),G.argmax(axis=1).tolist(),pack(power(T.conj().T@T,-.5))]
    assert best>1e-4 and max(vals)>(.45414 if d==3 else .29675),(name,best,max(vals))
    return row
def main(d):
    rows=[]
    for n in range(d+1,d*d+1):
        for seed in range(2):
            rows.append(make(*sample(d,n,1783+132*n+seed,seed==0),f'seed-{n}-{seed}'))
    for file in sorted(out.glob(f'walk-input-{d}-*.npz')):
        ar=np.load(file)
        for i,(f,A) in enumerate(zip(ar['frames'],ar['costs'])):
            rows.append(make(f,A,file.stem+'-'+str(i)))
    with gzip.open(out/f'cert{d}.json.gz','wt') as z:json.dump(rows,z,separators=(',',':'))
    print(d,len(rows))
if __name__=='__main__':main(int(sys.argv[1]))
