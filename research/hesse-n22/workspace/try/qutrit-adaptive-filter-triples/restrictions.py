from fast import *
from triples import H,psd,cl,sp,settings,program,traces
from itertools import permutations
s=traces[:,:12]
v0=.79313
cap=3/(1-v0)-2
pmax=56614308769/56888451169
g5=287/238800
g4=1229/83000
d5=.1295
d4=.3868
def eligibility(R):
    a=R[:,5:8]
    V,_=build(R)
    P0=outer(V,V)
    T=I-(col(a)*P0).sum(axis=1)
    w=np.roll(a,1,1);x=ct(P0,np.roll(P0,1,1))
    u=(w+a+np.sqrt((w-a)**2+4*w*a*x))*.5
    ok=(a.min(axis=1)>=.13174)&(a.max(axis=1)<=pmax+1.e-10)&((w+a).min(axis=1)>=.38715)&(u.min(axis=1)>=d4)
    h=tr(T);D=(a*a).sum(axis=1)
    ok&=(h>=1.5*.38715)&(D+h*h/3<=2.25)
    return ok
def filters(R,wide=0):
    a=R[:,5:8]
    V,Q=build(R);A=Aplanes(Q)
    P0=outer(V,V)
    T=I-(col(a)*P0).sum(axis=1)
    H=tr(T)
    assert np.min(H)>.1
    # Merge a deleted label into one of the retained labels. Filter the
    # weighted collection by the inverse square root of the total.
    def gen(c,d,g):
        G=I-np.einsum('ti,tijk->tjk',d,P0)
        e,u=np.linalg.eigh(G)
        assert np.min(e)>0 and np.min(a-d)>-1.e-8
        assert np.max(e[:,-1]/e[:,0])<=((1+np.sqrt(g))/(1-np.sqrt(g)))**2+1.e-8
        L=(u/np.sqrt(e[:,None,:]))@adj(u)
        W=L[:,None]@(col(a-d)*P0)@L[:,None]
        J=np.einsum('tkaij,tkji->ta',A[:,c],W).real-g*tr(W)@s[c]
        r=(1-g)*ct(T,L@L)-ct(T,L)**2/H
        assert max(r)<1.e-7
        return J[:,None,:]+col(r/cap)*s
    def cut(j,k,D):
        y=ct(P0[:,j],P0[:,k]);u=a[:,j];w=a[:,k]
        return np.minimum(1.,2*D/(u+w+np.sqrt((u-w)**2+4*u*w*y)))
    B=np.eye(3);z=np.zeros_like(a);out=[]
    for i,j,k in permutations(range(3)):
        for t in ([0.,.5,1.] if wide else [0.,1.]):
            d=z+B[j]*np.minimum(a[:,j:j+1],d5)*t
            c=np.arange(3);c[j]=i
            out.append(gen(c,d,g5))
        if j>k:continue
        c=np.array([i]*3)
        w=cut(j,k,d4)
        for t in ([0.,.5,1.] if wide else [0.,1.]):
            d=a*(1-B[i])*(t*w)[:,None]
            out.append(gen(c,d,g4))
        if wide:
            for l,m in [(j,k),(k,j)]:
                x=ct(P0[:,l],P0[:,m]);r=np.minimum(a[:,l],d4)
                u=(d4-r)*d4/np.maximum(d4-r+r*x,1.e-20)
                out.append(gen(c,r[:,None]*B[l]+np.minimum(u,a[:,m])[:,None]*B[m],g4))
    return np.concatenate(out,axis=1)
class Filtered:
    def __init__(self,Q,F,v=v0):
        N,b,c=program(Q,0,v)
        M=sp.vstack([N,-np.pad(F,((0,0),(0,10)))],format='csc')
        c.append(cl.NonnegativeConeT(len(F)))
        self.s=cl.DefaultSolver(sp.csc_matrix((22,22)),D[0],M,np.r_[b,np.zeros(len(F))],c,settings())
    def extreme(self,y):
        self.s.update(q=np.r_[y,np.zeros(10)])
        t=self.s.solve()
        if 'Solved' not in str(t.status) or max(t.r_dual,t.r_prim)>1.e-5:return None
        return np.array(t.x[:12])
def test(name):
    d=np.load(src/(name+'.npz'))
    R=d['rows'];C=d['cost'];ok=eligibility(R)
    g=np.full(len(R),-10.)
    g[ok]=np.einsum("tij,tj->ti",filters(R[ok],1),C[ok]).min(axis=1)
    if name=='freshq':
        ix=d['vals']<-1.e-8
        print(name,"miss",ix.sum(),"shape",sum(ix&ok),"filter",sum(ix&(g>=-1.e-8)))
        print("filter values",g[ix])
    else:
        u=d["weights"]
        print(name,"rows",len(R),"eligible",sum(ok),"mass",u@ok,"filtered",sum(g>=-1.e-8),"mass",u@(g>=-1.e-8))
if __name__=="__main__":
    test("richer");test("freshq")
