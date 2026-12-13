import numpy as np
rng=np.random.default_rng(42)
v=.79
a=(1-v)/3
I=np.eye(3)
def test(R,u,A):
    n=len(u)
    s=np.trace(A,axis1=1,axis2=2)
    S=v*R+a*I
    G=A-a*s[:,None,None]*I
    L=np.einsum("i,ijk->jk",u,G@S)
    M=np.einsum("i,ijk->jk",u,G@S@G)-L@L
    val=2*np.trace(M@M)-np.trace(M)**2
    if val<.00001:return
    D=G[:,None]-G
    b=np.linalg.eigvalsh(D+v*s[None,:,None,None]*I).min()
    if b<.00001:return
    H=np.trace(D@D@S,axis1=-1,axis2=-2)
    X=np.trace(A[:,None]@R,axis1=-1,axis2=-2)
    p=v*v*(s[:,None]+2*s.max())*X-H+I[0,0]*np.eye(n)
    q=v*v*(s*s/3+s*(u@s/3)-X@(u*s/3))-H@u/3
    if min(q.min(),p.min())<=.00001:return
    print(val,b,p.min(),q.min(),s,flush=True)
    return True
V=np.array([np.roll([0,k,1],j) for k in (1,-1) for j in range(3)])
R=V[:,:,None]*V[:,None,:]/2
for t in range(10,61):
 for h in range(1,10):
    A=(I-R)/2
    A[0]=(h*R[3]+(10-h)*I[:1].T@I[:1])*t/100
    if test(R,np.ones(6)/2,A):print(t,h);quit()
