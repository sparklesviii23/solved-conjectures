"""Balanced polynomial interpolation for Hesse, the flagged tetrahedron and Two-Trine."""
import numpy as np
from balance import tr,star,I,P,channel
x=1/np.sqrt(3)
p=np.sqrt(4+4*np.cos(np.pi/9))
q=(p*p-3)/2
r=np.sqrt(3/8)
h=p*q-r
b=3+x
f=min(np.roots([b*b,4/3-2*b,1/3]))
a=21/50
c=np.sqrt(1-a*a)
def adj(B):
    return B@B-3*B+((9-tr(B@B))/2)[...,None,None]*I
def channels(V):
    B=V@star(V)
    G=star(V)@V
    S=(tr(B@B)-3)/2
    D=np.linalg.det(G).real
    H=8*(S+D-1)
    F=(5*S+14*D-9)/2
    T=(27-21*S-30*D)/2
    Y=(((3+q)*I-B+p/r*adj(B))@V)/h
    def times(W,v):return W[...,None,None,None]*v
    yield times(D*H**2,channel(Y)/2)
    for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
        u,v,w=V[...,i],V[...,j],V[...,k]
        X,Y=P(u),P(v)
        z=abs(G[...,i,j])**2
        L=X+Y-X@Y-Y@X
        N=(1-z)[...,None,None]*I-L
        def mul(B,v):return (B@v[...,None])[...,0]
        def mat(E,J,K):
            R=np.empty_like(V)
            R[...,i]=E
            R[...,j]=J
            R[...,k]=K
            return R
        A=np.zeros((*B.shape[:-2],3,3,3),complex)
        for t in (u,v):
            o=Y if t is u else X
            vv=mul(o,t)/x
            e=(t+vv)/np.sqrt(2*(1+x))
            m=(t-vv)/np.sqrt(2*(1-x))
            if t is v:m=-m
            for sign in (-1,1):
                g=np.sqrt(.5-f)*m+sign*np.sqrt(f)*w
                A+=channel(mat(e/np.sqrt(2)+g,e/np.sqrt(2)-g,
                            np.sqrt(2*f)*m-sign*np.sqrt(1-2*f)*w))/8
        yield times(D*F**2*3*z,A)
        l=3*np.sqrt(3)/2*mul(L,w)
        m=3/np.sqrt(2)*mul(X-Y,w)
        d=3*np.sqrt(1.5)/2*mul(N,w)
        z0=c*l-a*d
        U=mat((z0+m)/np.sqrt(2),(z0-m)/np.sqrt(2),a*l+c*d)
        yield times(D*T**2*((9*z-1)/2)**2,channel(U)/2)
def generators(V):
    return sum(channels(V))
if __name__=='__main__':
    import interpolate as a0
    a0.generators=generators
    a0.verify(False)
    a0.report()
