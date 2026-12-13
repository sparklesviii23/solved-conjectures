import numpy as np
def cyc(x):return np.array([np.roll(x,j) for j in range(3)])
I=np.eye(3);S=cyc([0,1,-1])
def P(x):return x[:,None]*x[None,:]
def piv(V):
    yield from I
    for i in range(3):
        F=V.copy()
        O=I-P(F[i])
        j,k=(i+1)%3,(i+2)%3
        W=V[[j,k]]@O
        a,b,c=np.linalg.svd(W,full_matrices=False)
        F[[j,k]]=a@c
        yield from F
def trial(t):
    x=1-2*t*t;y=2*t;v=np.array([x,y,y])/(1+2*t*t)
    a=np.array([-2*y,x,x]);a/=np.linalg.norm(a);b=S[0]/np.sqrt(2)
    V=cyc(v)
    u=np.array(list(piv(V)))
    rot=np.array([np.linalg.solve(I-z*S,I+z*S)[0] for z in np.arange(-50,51)/500])
    for h in range(3,19):
        for j in range(1,10):
            if h*(20-h)<=j*j:continue
            A=(h*P(a)+(20-h)*P(b)+j*(np.outer(a,b)+np.outer(b,a)))/20
            val=np.einsum("ni,ij,nj->n",rot,A,rot)
            z=val.min()
            if z>=.0689:continue
            B=np.roll(A,(1,1),(0,1));C=np.roll(A,(2,2),(0,1))
            if min(np.linalg.eigvalsh(A-B)[0],np.linalg.eigvalsh(B-A)[0])<-.792: continue
            D=B-C
            Q=I-u[:,:,None]*u[:,None,:]
            e=np.einsum('ni,ij,nj->n',u,A,u)+(Q@(B+C)).trace(axis1=1,axis2=2)/2
            e-=np.sqrt(np.maximum(0,(2*(Q@D@Q@D).trace(axis1=1,axis2=2)-(Q@D).trace(axis1=1,axis2=2)**2)))/2
            if min(e)/3>.069:yield min(.06895-z,min(e)/3-.06896),t,h,j,val.argmin()-50,z,min(e)/3
r=[x for n in range(6,23) for x in trial(1/n)]
print(sorted(r,reverse=True)[:3])
