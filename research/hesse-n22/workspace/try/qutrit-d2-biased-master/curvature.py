from coupled import *
def directions():
    M=phase(0)/np.sqrt(3);z=pack(M)
    # Horizontal tangent, orthogonal to right-unitary rotations and row phases.
    def lift(x):
        a,b=x.reshape(2,-1,3)
        E=a+1j*b
        return pack(E-M@(star(M)@E))
    A=np.stack([lift(x)for x in np.eye(54)])
    C=np.stack([lift(pack(1j*e[:,None]*M))for e in np.eye(9)])
    C=la.orth(C.T,rcond=1.e-9)
    A=A-(A@C)@C.T
    Q=la.orth(A.T,rcond=1.e-9).T
    assert len(Q)==28
    return z,Q
def mat(z,Q,h,power=2,mode='B'):
    n=len(Q)
    ref=get(*rayframe(z),power,True)
    base=energy(ref,mode)[-1]
    def fields(x):
        g=get(*rayframe(z+x),power,True)
        C,g0,x,_=energy(g,mode)
        return np.r_[g['c'],g['nu']],C,x,g['g0'][g['ok']]
    def fun(x):
        return get(*rayframe(z+x),power)
    obs=[(fields(h*w),fields(-h*w))for w in Q]
    a=np.stack([(u+v)/(2*h*h)for (u,*_),(v,*_) in obs])
    D,F,R=[np.stack([(u[k]-v[k])/(2*h)for u,v in obs])for k in range(1,4)]
    A=np.diag(a[:,0])
    for i,j in combinations(range(n),2):
        x=(Q[i]+Q[j])*h
        A[i,j]=A[j,i]=((fun(x)+fun(-x))/(2*h*h)-a[i,0]-a[j,0])/2
    keep=ref['ok']
    U=np.einsum('ita,tab,jtb,t->ij',R,ref['inv'][keep],R,ref['p'][keep],optimize=True)*.5
    def solve(A,D):
        B=D@np.linalg.pinv(base,rcond=1.e-9)@D.T/4
        w,V=la.eigh(B,A)
        return max(0,w[-1])**.5,V[:,-1]/np.linalg.norm(V[:,-1])
    y,b=solve(A,D);w,c=solve(A+U,D-2*F)
    return y,w,np.linalg.eigvalsh(A)[[0,-1]],np.linalg.eigvalsh(base)[[0,-1]],b@Q,c@Q
if __name__=="__main__":
    z,Q=directions()
    for step in (.0004,.0002,.0001):
        for mode in ('B','N','E'):
            y,w,aa,kk,a,b=mat(z,Q,step,mode=mode)
            print('step',step,mode,'raw',y,'adjusted',w,'polar curvature',aa,'price curvature',kk,flush=True)
            if step==.0002 and mode=='B':
                for h in [.0001,.001,.01,.05,.1,.2,.3]:
                    row=report('worst',*rayframe(z+h*a))
                    print('  actual',h,'nu',row[1],'cross/sqrt(nu)',row[4]/np.sqrt(row[1]),'finite ratio',row[9],'finite value',row[10],flush=True)
                np.savez('direction.npz',z=z,Q=Q,a=a,b=b)
