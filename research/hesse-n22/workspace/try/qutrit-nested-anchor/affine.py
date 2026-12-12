"""A subspace of the ordered-pair reduction, affine in p and reciprocal p."""
import nested
from nested import *
def simple_layout(D,H,degree,M=False):
    d=9*(D+1)+2*(D+2);h=9*(H+1)+2*(H+2)
    return d,h,d+2*h+int(M)*(H+2)+3+int(M)
def simple_form(r,b,F,f,i,j,k,p,q,a,D,H,degree,M=0,mode='weight'):
    d,h,l=simple_layout(D,H,degree,bool(M));m=9*(H+1)
    T=np.eye(12)[::4];z=T[k]
    W=np.zeros((l+1,12))
    w=1-a;N=8
    top=a if mode=='weight' else 1/3;low=max(0,w-7*top)
    for ii,jj,u,v in [(i,j,p,q),(j,i,q,p)]:
        u0=u;v0=v
        if os.getenv('BERN'):
            n=int(os.getenv('BERN'))
            u=max(0,(n*u-top)/(n-1));v=max(0,(n*v-top)/(n-1))
        W[:d]-=(9*u0)*(9*v0)*(direct(r,b,ii,jj,u,v,D)-a*F[occ(ii,jj)])
        B=[]
        for x,y,g,t in [(ii,k,u,a),(k,ii,a,u)]:
            fs=f[occ(x,y)]
            g0=direct(r,b,x,y,g,t,H)
            term=9*u0*9*v0*((w-u)*fs-g0)
            chord=(N-1)*(w-low-top+u)/((w-low)*(w-top))
            term[m:]=9*u*(9*v*chord-9)*fs[m:]*.1
            if os.getenv('EXACT'):
                term[m:]=9*u0*(9*v0*(N-1)-9*(w-u))*fs[m:]*.1
            B.append(term)
        angle=abs(r[ii].conj()@r[k])**2
        if M:
            V=(w-u)*T[jj]-(M*z-u*T[ii])
            B.append(np.stack([9*u0*9*v0*(2*angle-1)**l0*V for l0 in range(H+2)]))
        B=np.vstack(B);t0=d
        W[t0:t0+len(B)]+=B;t0+=len(B)
        y=np.einsum('dab,ba->d',b[k],np.outer(r[ii],r[ii].conj())).real
        u,v=u0,v0
        W[t0]+=9*(u-w/N)*z
        W[t0+1]+=9*(u*angle-(1/3-a)/N)*z
        W[t0+2,k*4:k*4+4]+=9*u*y
        W[t0+2]-=9/(3*N)*z
        if M:W[t0+3]+=9*(u*T[ii]-M*z/N)
        W[-1]+=9*u*T[ii]
    return W
# For the chord replacement the sign of each combined count coefficient
# has to be checked as well. This is diagnostic only.
if os.getenv('BERN'):
    nested.weights=lambda a,mode,n: np.linspace(0,a if mode=='weight' else 1/3,int(os.getenv('BERN'))+1)
nested.layout=simple_layout;nested.form=simple_form
if os.getenv('BOX'):nested.feasible=lambda *args:True
if __name__=='__main__':run(float(sys.argv[1]),*map(int,sys.argv[2:8]),*map(float,sys.argv[8:10]),*sys.argv[10:])
