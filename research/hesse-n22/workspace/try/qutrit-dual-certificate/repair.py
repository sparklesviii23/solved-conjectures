"""Find corrections for small eigenvalues by successive minimum-norm steps."""
from project import *
from facial import rounded
def repair(tag,destination=None):
    if destination is None:destination=tag+'-candidate.gz'
    L,W=read(destination)
    v=np.array([k/L for k in W])
    v0=v.copy()
    sol=load(tag)
    C=form(sol,len(v))[:,:-1]
    R=splu((C@C.T).tocsc())
    blocks=[(j,D,S,matrix(tag,j),rounded(tag,j)) for j,D,S in sections(tag)]
    for it in range(40):
        G=[];h=[];subset=[];worst=100.
        for j,D,S,T,N in blocks:
            for i,k,n,d,M,a in matblocks(T@v[S],D):
                if i in N:
                    u=la.null_space(N[i])
                    if not u.shape[1]:continue
                    M=u.T@M@u
                w,U=np.linalg.eigh(M)
                worst=min(worst,w[0])
                for ix in np.nonzero(w<1.e-7)[0]:
                    x=U[:,ix] if i not in N else u@U[:,ix]
                    l,r=np.tril_indices(n)
                    g=np.zeros(len(v));g[S]=(x[l]*x[r]*np.where(l==r,1.,2.))@T[a]/d
                    G.append(g);h.append(4.e-7-w[ix]);subset.append((j,i))
        print("iteration",it,"worst",worst,"cuts",len(G),"step to date",max(abs(v-v0)),flush=True)
        if not G:break
        G=np.array(G).T
        for _ in range(3):G-=C.T@R.solve(C@G)
        y=G.T@G
        # Minimum norm subject to first-order lower bounds on the selected eigenvalues.
        z=la.lstsq(y,h,cond=1.e-12)[0]
        v+=G@z
    L,W=snap(sol,v)
    u=np.array([k/L for k in W])
    print("den",L.bit_length(),"bits","snap",np.max(abs(u-v)),"change",np.max(abs(u-v0)),flush=True)
    if numeric(tag,u,True)[0]>0:dump(tag+'-exact.gz',L,W)
if __name__=="__main__":repair(*sys.argv[1:])
