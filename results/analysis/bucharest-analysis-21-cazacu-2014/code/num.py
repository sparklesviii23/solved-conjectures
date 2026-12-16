# Numerical Rayleigh quotient  min int|grad u|^2 / int V u^2 on square [-1,1]^2, poles a1=(0,1), a2=(0,-1),
# V = |a1-a2|^2/(|x-a1|^2 |x-a2|^2).  N=2, n=2: N^2/n^2 = 1.
import numpy as np, scipy.linalg as sl, sys
deg=int(sys.argv[1]); m=int(sys.argv[2])
# graded composite Gauss in each variable (grading toward 0 in x and toward +-1 in y)
g,w=np.polynomial.legendre.leggauss(20)
def comp(breaks):
    X=[];W=[]
    for a,b in zip(breaks[:-1],breaks[1:]):
        X+=list((b-a)/2*g+(a+b)/2); W+=list((b-a)/2*w)
    return np.array(X),np.array(W)
gx=np.concatenate([-np.geomspace(1,1e-6,m)[:-1],[0],np.geomspace(1e-6,1,m)[1:]]); gx=np.unique(np.concatenate([gx,[-1,1]]))
t=np.geomspace(1e-6,1,m); gy=np.unique(np.concatenate([-1+t,1-t,[-1,0,1]]))
X,WX=comp(np.sort(gx)); Y,WY=comp(np.sort(gy))
XX,YY=np.meshgrid(X,Y,indexing='ij'); WW=np.outer(WX,WY)
V=4/((XX**2+(YY-1)**2)*(XX**2+(YY+1)**2))
b=(1-XX**2)*(1-YY**2); bx=-2*XX*(1-YY**2); by=-2*YY*(1-XX**2)
idx=[(i,j) for i in range(deg+1) for j in range(deg+1-i)]
Phi=[];Px=[];Py=[]
for i,j in idx:
    mo=XX**(2*i)*YY**(2*j)
    mx=(2*i)*XX**(2*i-1)*YY**(2*j) if i>0 else 0*XX
    my=(2*j)*XX**(2*i)*YY**(2*j-1) if j>0 else 0*XX
    Phi.append(b*mo); Px.append(bx*mo+b*mx); Py.append(by*mo+b*my)
k=len(idx); A=np.zeros((k,k)); B=np.zeros((k,k))
for a in range(k):
    for c in range(a,k):
        A[a,c]=A[c,a]=np.sum(WW*(Px[a]*Px[c]+Py[a]*Py[c])); B[a,c]=B[c,a]=np.sum(WW*V*Phi[a]*Phi[c])
ev,vec=sl.eigh(A,B)
print('deg',deg,'basis',k,'min Rayleigh',ev[0])
np.save('vec.npy',vec[:,0])
