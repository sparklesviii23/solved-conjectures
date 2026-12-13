"""Simultaneous correction by Cayley rotations. Floating-point discovery."""
from coupled import K,rayframe
from oracle import *
import csv
def unpack(x):
    return x[:x.size//2]+1j*x[x.size//2:]
def system(r,u,copies=2):
    J,D,w=moments(r,u,2)
    w=w/w.sum()
    L,_,R=np.linalg.svd(r[J].swapaxes(1,2))
    base=L@R
    m=np.bincount(J.ravel(),weights=w.repeat(3),minlength=len(r))
    T=w[:,None]/m[J]
    q=comp(r)
    return J,T,q,base
def evaluate(x,data,target=ah,record=False):
    J,T,q,V=data
    Y=np.einsum('cta,aij->ctij',x.reshape(-1,len(J),6),K)
    A=np.linalg.inv(I-.5*Y);U0=2*A-I;U=V@U0
    H=U.swapaxes(-1,-2)
    z=np.einsum('tjkl,ctjk->ctjl',q[J].conj(),H)
    B=np.zeros((len(q),2,2),complex)
    np.add.at(B,J.ravel(),(P(z).mean(0)*T[:,:,None,None]).reshape(-1,2,2))
    e,R=np.linalg.eigh(B)
    if record:return e,U,B
    d=np.maximum(e-target,0.)
    W=(R*d[:,None,:])@star(R)
    g=np.einsum('tjkl,tjlm,ctjm,tj->ctjk',q[J],W[J],z,T,optimize=True)
    F=star(V@A)@g.swapaxes(-1,-2)@star(A)
    v=1.e4*np.sum(d*d)
    b=(4.e4/len(U))*np.einsum('ctij,aij->cta',F.conj(),K).real
    return v,b.ravel()
def solve(r,u,rounds=100,copies=2,seed=89):
    data=system(r,u)
    J,T,q,V=data
    x=np.zeros((copies,len(J),6))
    start=evaluate(x,data,record=True)[0].max()
    rng=np.random.default_rng(seed)
    hist=[start];n=0
    if start>ah+1.e-11:
        for i in range(3):
            if i:
                dx=rng.normal(size=x.shape)
                x+=(.025 if i==1 else .15)*(dx-dx.mean(0))
            opt=minimize(evaluate,x.ravel(),args=(data,ah-1.e-7),method='L-BFGS-B',jac=True,options=dict(ftol=1.e-15,gtol=1.e-11,maxiter=rounds,maxcor=14))
            n+=opt.nit
            x=opt.x.reshape(x.shape)
            hist.append(evaluate(x,data,record=True)[0].max())
            if hist[-1]<ah:break
    e,U,B=evaluate(x,data,record=True)
    return 1-3*start,1-3*e.max(),n,hist,U
def cases(allrows=False):
    yield from frames()
    rng=np.random.default_rng(1285)
    for n in range(4,10):
        for i in range(10):
            z=rng.normal(size=6*n)
            yield f'rand{n}_{i}',*rayframe(z)
    if allrows:
        for n in range(6,10):yield from corpus(n)
def main():
    r,u=rayframe(np.random.default_rng(715).normal(size=42))
    g=system(r,u);rng=np.random.default_rng(7152)
    x=rng.normal(size=12*len(g[0]))*.1;y=rng.normal(size=len(x));y/=np.linalg.norm(y)
    h=1.e-5
    a=evaluate(x,g)[1]@y;b=(evaluate(x+h*y,g)[0]-evaluate(x-h*y,g)[0])/(2*h)
    print('derivative',a,b,flush=True)
    assert abs(a-b)<1.e-5
    count=fail=0;worst=1.
    with open('scores.csv','w',buffering=1)as fp:
        fp.write('name,n,initial,final,iterations,unitarity,frame\n')
        for name,r,u in cases(len(sys.argv)>1):
            v0,v,n,hist,U=solve(r,u)
            err=np.max(abs(star(U)@U-I))
            f=np.linalg.norm(r.T@(u[:,None]*r.conj())-I)
            fp.write(','.join(map(str,(name,len(r),v0,v,n,err,f)))+'\n')
            count+=1;worst=min(worst,v);fail+=v<vh-1.e-8
            if count<=9 or v<vh-1.e-8:print(name,v0,v,n,hist,flush=True)
            if count%100==0:print(count,worst,fail,flush=True)
    print('total',count,'worst',worst,'misses',fail,flush=True)
if __name__=='__main__':main()
