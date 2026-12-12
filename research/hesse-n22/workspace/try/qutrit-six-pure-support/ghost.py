from cyclic import *
def local(s,j,phi=-.25):
    a=1/np.sqrt(s);b=np.sqrt(1-a*a)
    w=phi+1j*j
    U=np.array([[1.,0,0],[0,w,np.sqrt(max(0,1-abs(w)**2))],[0,np.sqrt(max(0,1-abs(w)**2)),-w.conjugate()]])
    return np.stack([np.eye(3),U])@np.array([[b,0],[-a,0],[0,1]])
def model(v):
    alpha=(1-v)/3
    I=np.eye(3)
    p=cp.Variable(2)
    B=[cp.Parameter((3,3),hermitian=True) for _ in range(4)]
    Y=[np.diag([1.,0,0]),p[0]*B[0]+p[1]*B[1],p[0]*B[2]+p[1]*B[3]]
    gap=cp.Variable()
    c=[p>=0]
    for J in [(0,0,1),(0,1,1),(1,1,2),(0,1,2)]:
        X=cp.Variable((3,3),hermitian=True)
        a=cp.Variable(3)
        c.extend([Y[i]-X-a[j]*I>>0 for j,i in enumerate(J)])
        c.append(cp.real(cp.trace(X))+cp.sum(a)>=gap+alpha*sum(1 if i==0 else cp.sum(p) for i in J))
    q=cp.Problem(cp.Maximize(gap),c)
    def f(s,j,phi=-.25):
        N=local(s,j,phi)
        for t in range(4):
            w=N[t//2,:,t%2]
            B[t].value=np.outer(w,w.conjugate())
        return q.solve(solver="CLARABEL"),p.value
    return f
if __name__=="__main__":
    f=model(.79313)
    for s in np.linspace(1.6,3,15):
        ok=[]
        for j in np.linspace(0,np.sqrt(.9375),51):
            h,p=f(s,j)
            if h>=0:ok.append((j,h,p))
        print(round(s,2),'j-range',[(round(j,5),round(h,6),np.round(p,5)) for j,h,p in (ok[:1]+ok[-1:])],'cap',round(np.sqrt((5*min(1,1/(s-1))-1)/4-.0625),5),flush=True)
