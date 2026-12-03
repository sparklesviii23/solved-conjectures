"""Finite necessary LP for a universal pointwise G1 majorant, pivot-conditioned."""
from pathlib import Path
import itertools,json,sys
import numpy as np
from scipy.special import eval_jacobi
from scipy.optimize import linprog
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'qutrit-core4-proof'))
from pg import lift, polar
CUT=43253/1586506

def samples(rec, y):
    c=np.array(rec['c'])
    R=np.array(rec['re'])+1j*np.array(rec['im'])
    n=len(c)
    Y=lift(R,y)
    s=np.trace(Y,axis1=1,axis2=2).real
    ev,U=np.linalg.eigh(Y)
    B=(U*np.sqrt(np.maximum(ev,0))[:,None,:])@U.conj().swapaxes(1,2)
    HS=np.einsum('iab,jba->ij',B,B).real
    assert abs(c@s-1)<1e-8 and np.min(s)>=-1e-12
    s=np.maximum(s,0)
    cost=np.zeros((n,n,n))
    volume=cost.copy()
    for T in itertools.combinations(range(n),3):
        X=R[list(T)].T
        D=abs(np.linalg.det(X))**2
        V=polar(X)
        Z=V.conj().T@Y[list(T)]@V
        branches=[]
        for a,b in itertools.combinations(range(3),2):
            h=3-a-b
            plane=np.ix_([a,b],[a,b])
            branches.append(Z[h,h,h].real+np.trace(Z[b][plane]).real+
                            np.linalg.eigvalsh((Z[a]-Z[b])[plane])[0])
        for perm in itertools.permutations(T):
            cost[perm]=min(branches)
            volume[perm]=D
    batches=[]
    triples=[]
    for k in range(n):
        keep=np.arange(n)!=k
        labels=np.flatnonzero(keep)
        q=c[keep]/(3-c[k])
        m=3-c[k]
        heights=R[keep]@R[k].conj()
        rays=R[keep]*np.exp(-1j*np.angle(heights))[:,None]
        height=abs(heights)
        phi=rays-height[:,None]*R[k]
        t=np.linalg.norm(phi,axis=1)**2
        ip=phi.conj()@phi.T
        tt=t[:,None]*t
        z=np.divide(ip,np.sqrt(tt),out=np.zeros_like(ip),where=tt>1e-24)
        p=np.minimum(1,abs(z)**2)
        si=s[keep]
        g=np.sqrt(si[:,None]*si)
        avg=lambda a:(a[:,None]+a)/2
        H=HS[np.ix_(keep,keep)]
        cond=m*avg(si)+c[k]*s[k]
        D=volume[k][np.ix_(labels,labels)]
        loss=m*m/2*D*cost[k][np.ix_(labels,labels)]
        incl=m*m/2*D*(si[:,None]+si+s[k])
        # Average over k with probabilities c_k/3, and i,j with q_i q_j.
        # All three budget choices then integrate to S=sum c_i tr Y_i.
        budget=cond
        free=[3*s[k]-cond,incl-cond]
        ct=t-2/m
        for f in (si,si*t,np.full_like(t,s[k])):
            free.append((f[:,None]*ct+ct[:,None]*f)/2)
        for f in (si,si*t,si*(1-t)):
            free.append(ip.real*(f[:,None]*height+height[:,None]*f))
        positive=[(avg(t*(1-t))-CUT/m)*s[k]]
        # Global Bessel slack, expanded under the pivot-excluded conditional pair law.
        positive.append(2*cond-(m*m*H+c[k]*m*(HS[k,keep][:,None]+HS[k,keep])+c[k]**2*s[k]))
        # Centered low mode h=sqrt(1-t)phi. Its q-weighted Gram norm is <=1/m.
        low=height[:,None]*height*ip.real
        positive.append((avg(si)-g)/m-g*low)
        for a in (1,2):
            for degree,order in ((0,1),(1,0),(0,2),(1,1),(2,0),(2,2),(3,0)):
                K=tt**a*(z**order).real*eval_jacobi(degree,0,order,2*p-1)
                positive.extend([K*g,K*H])
        shape=loss.shape
        def flat(columns):
            return np.column_stack([np.broadcast_to(col,shape).ravel() for col in columns])
        F=flat(free)
        P=flat(positive)
        w=(q[:,None]*q).ravel()
        # The first two signed budget differences cancel only after the pivot average.
        assert np.max(abs(w@F[:,2:]))<2e-7
        assert np.min(w@P)>-1e-7
        left,right=np.meshgrid(labels,labels,indexing='ij')
        triples.extend((k,int(i),int(j)) for i,j in zip(left.ravel(),right.ravel()))
        batches.append((flat([budget]),F,P,loss.ravel(),w*c[k]/3))
    parts=[np.concatenate(col) for col in zip(*batches)]
    b,f,p,L,w=parts
    assert abs(w@b[:,0]-1)<2e-8 and np.max(abs(w@f))<1e-7
    array=np.column_stack([-b,-f,p,L])
    keys,groups=np.unique(np.sort(triples,axis=1),axis=0,return_inverse=True)
    total=np.bincount(groups,weights=w)
    merged=np.zeros((len(keys),array.shape[1]))
    np.add.at(merged,groups,array*w[:,None])
    return array,merged/total[:,None],f.shape[1],triples,keys.tolist()

def main():
    source=HERE.parent/'qutrit-irreducible-g1-rerun'
    rows=[]
    for path in sorted(source.glob('n*.json')):
        eligible=[r for r in json.loads(path.read_text()) if r['lower']>=CUT]
        for r in sorted(eligible,key=lambda v:v['rules']['G1'][0])[:2]+[max(eligible,key=lambda v:v['lower'])]:
            y=np.array(r['rules']['G1'][1])
            rows.append(samples(r,y))
            iso=np.zeros_like(y)
            iso[:,0]=1/6
            rows.append(samples(r,iso))
    assert len(rows)==48
    for mode,name in enumerate(('pivot','permutation_sum')):
        data=np.concatenate([r[mode] for r in rows])
        A,loss=data[:,:-1],data[:,-1]
        free=rows[0][2]
        bounds=[(0,None)]+[(None,None)]*free+[(0,None)]*(A.shape[1]-1-free)
        result=linprog(np.r_[1.,np.zeros(A.shape[1]-1)],A_ub=A,b_ub=-loss,bounds=bounds,method='highs')
        assert result.success, result.message
        weights=-result.ineqlin.marginals
        dual_rhs=weights@loss
        assert abs(dual_rhs-result.fun)<1e-7
        active=np.flatnonzero(weights>1e-10)
        gradient=weights[active]@A[active]+np.eye(1,A.shape[1])[0]
        assert min(gradient)>-1e-7 and np.max(abs(gradient[1:1+free]))<1e-7
        keys=[(case,*key) for case,r in enumerate(rows) for key in r[3+mode]]
        fname='lp_witness.npz' if mode==0 else 'permutation_sum_witness.npz'
        np.savez_compressed(HERE/fname,rows=A[active],costs=loss[active],weights=weights[active],
                            multipliers=result.x,case_and_labels=np.array(keys)[active])
        print(f'float: {name}, {len(rows)} frame/cost cases, {len(loss)} rows, {A.shape[1]} variables')
        print(f'float: tau={result.fun:.10f}, v={1-3*result.fun:.10f}, target excess={result.fun-1/12:.10f}')
        print(f'float: {len(active)} positive dual weights, dual objective {dual_rhs:.10f}, max violation {np.max(A@result.x+loss):.3g}')
if __name__=='__main__':
    main()
