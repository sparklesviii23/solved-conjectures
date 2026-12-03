from search import *
from scipy.optimize import minimize
import cvxpy as cp
def bounds(g):
    g=np.array(g,complex);g/=np.linalg.norm(g);z=np.exp(2j*np.pi/3)
    U=np.array([np.roll(np.diag(z**(j*np.arange(3))),k,axis=0) for j,k in itertools.product(range(3),repeat=2)])
    C=np.linalg.svd(g.conj()[None,:])[2][1:].conj().T
    A=unpack(np.eye(9),3)
    W=U[:,None]@A@U.conj().transpose(0,2,1)[:,None];B=C.conj().T@W@C
    t=B.trace(axis1=2,axis2=3).real/2
    v=np.stack([B[:,:,0,1].real,B[:,:,0,1].imag,(B[:,:,0,0]-B[:,:,1,1]).real/2]).real
    piv=(g.conj()@W@g).real;dd=(g.conj()@A@g).real-A.trace(axis1=1,axis2=2).real/3
    x=cp.Variable(9);h=cp.Variable();a=cp.Variable();j,k=np.array(list(itertools.combinations_with_replacement(range(9),2))).T
    obj=h-cp.sum(cp.multiply(A.trace(axis1=1,axis2=2).real,x))/1 # white score = tr W
    c=[3*dd@x==1,A.trace(axis1=1,axis2=2).real@x==0,piv@x<=a,cp.norm(cp.vstack([(V[j]-V[k])@x for V in v]),axis=0)+(t[j]+t[k])@x+a<=h]
    pr=cp.Problem(cp.Minimize(obj),c);pr.solve(solver='CLARABEL')
    return pr.value,np.einsum('j,ajkl->akl',x.value,W),U@g/np.sqrt(3)
def run():
    rng=np.random.default_rng(4577);best=1
    for k in range(200):
        if k==0:g=np.array([0.,1.,-1.],complex)
        elif k<70:g=np.array([0.,1.,-1.],complex)+(.12,.04,.012)[k%3]*(rng.normal(size=3)+1j*rng.normal(size=3))
        elif k%5:g=gbest+(.16,.055,.018,.007)[k%4]*(rng.normal(size=3)+1j*rng.normal(size=3))
        else:g=rng.normal(size=3)+1j*rng.normal(size=3)
        val,W,f=bounds(g)
        if val<best:
            best=val;gbest=g/np.linalg.norm(g);print(k,val,flush=True)
            if val<.68118:
                np.save(root/'walk-whbad.npy',f);(root/'wh-witness.json').write_text(json.dumps(packc(W)))
if __name__=='__main__':run()
