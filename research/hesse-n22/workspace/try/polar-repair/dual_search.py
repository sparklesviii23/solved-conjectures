"""Smooth support-function minimization; raw spectra only generate certificates."""
from stress import *
from scipy.optimize import minimize
from scipy.special import logsumexp
def herm_basis(d):
    B=[]
    for k in range(d):
        A=np.zeros((d,d),complex);A[k,k]=1;B.append(A)
    for j,k in itertools.combinations(range(d),2):
        for value in [1,1j]:
            A=np.zeros((d,d),complex);A[j,k]=value/np.sqrt(2);A[k,j]=A[j,k].conj();B.append(A)
    return np.array(B)
def prep(f):
    n,d=f.shape;ids,q,G=basis(f);B=herm_basis(d)
    coeff=lambda A:(A.reshape(-1,d*d)@B.reshape(d*d,-1).conj().T).real
    E=f[:,:,None]*f[:,None,:].conj();c=np.sum(abs(f)**2,axis=1)
    T=c[:,None,None]*np.eye(d)/d
    return coeff(G),q,B,coeff(E-T),coeff(T),ids
def fit(f,data,b=None,canonical=False,stages=None,initial=None):
    n,d=f.shape;G,q,B,D,Z,ids=data;den=(D*D).sum()
    edges=np.array(list(itertools.combinations(range(n),2)) if b is None else [(i,b) for i in range(n) if i!=b])
    ia,ja=edges.T
    def evalw(vec,temp,final=False):
        vec=vec.reshape(n,-1);A=vec+(1-(vec*D).sum())*D/den
        V=A@G.T
        if canonical:
            score=V[ids,np.arange(len(q))]@q;grad=np.zeros_like(A);np.add.at(grad,ids,q[:,None]*G)
            probs=None
        else:
            top=V.max(axis=0);P=np.exp((V-top)/temp);ss=P.sum(axis=0);P/=ss
            score=(top+temp*np.log(ss))@q;grad=(P*q)@G;probs=P
        W=np.einsum('nk,kij->nij',A,B);delta=W[ia]-W[ja];e,U=np.linalg.eigh(delta)
        em=np.maximum(e,0);soft=em+temp*np.log1p(np.exp(-abs(e)/temp))
        H=np.r_[score,W[ja].trace(axis1=1,axis2=2).real+soft.sum(axis=1)]
        wt=np.exp((H-max(H))/temp);su=wt.sum();wt/=su
        value=max(H)+temp*np.log(su)-(A*Z).sum()
        if final:return value,W,wt[0],probs
        g=grad*wt[0]-Z;coef=1/(1+np.exp(np.clip(-e/temp,-600,600)))
        proj=(U*coef[:,None,:])@U.conj().transpose(0,2,1)
        vecs=(proj.reshape(-1,d*d)@B.reshape(d*d,-1).conj().T).real
        np.add.at(g,ia,wt[1:,None]*vecs);np.add.at(g,ja,wt[1:,None]*(B.trace(axis1=1,axis2=2).real-vecs))
        return value,(g-(g*D).sum()*D/den).ravel()
    x=np.zeros(n*d*d) if initial is None else initial
    for temp,steps in stages or [(.02/n,35),(.004/n,55)]:
        r=minimize(evalw,x,args=(temp,),jac=True,method='L-BFGS-B',options=dict(maxiter=steps,ftol=1e-13,maxcor=12));x=r.x
    return evalw(x,temp,True),x
if __name__=='__main__':
    mode=sys.argv[1];ans={}
    for d in [3,4]:
        for n in range(d+1,d*d+1):
            for seed in range(3):
                f=frame('random',d,n,seed);res,_=fit(f,prep(f));val=res[0]
                name=f'{d}-{n}-{seed}';ans[name]=val;print(name,val,flush=True)
                (p/'dual_stress.json').write_text(json.dumps(ans))
