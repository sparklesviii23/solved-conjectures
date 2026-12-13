from balance import *
def once(r,u):
    J,T,Q,U=system(r,u)
    a,D=fields(U,J,T,r)
    w=moments(r,u,2)[2];w/=w.sum()
    p=np.bincount(J.ravel(),weights=w.repeat(3))/3
    L=null_space(np.tile([1.,0.,0.,0.],len(r))[None,:]).T
    G=L@(D/np.sqrt(w)[None,:,None]).reshape(len(a),-1)
    g=G@G.T
    H=np.linalg.solve(g,L)
    def trial(z):
        k=-(G.T@(H@z)).reshape(len(w),6)/np.sqrt(w)[:,None]
        h=(k*k).sum(1)
        cost=np.bincount(J.ravel(),weights=(T*h[:,None]).ravel())
        b=np.zeros((len(p),4));b[:,0]=cost
        t=a+np.einsum('ita,ta->i',D,k)+b.ravel()
        return val(t),b.ravel(),w@h
    s0=p@a[::4]
    f,b,c=trial(a)
    h,y,d=trial(a+b)
    return ah-s0,c,(f-s0),(h-s0),np.linalg.eigvalsh(g)[0]
if __name__=='__main__':
    for name,r,u in paths():
        if not name.startswith('hesse_'):continue
        s,c,f,h,e=once(r,u)
        if name.startswith('hesse_9_0_'):print(name,s,c/s,f/s,h/s,e)
