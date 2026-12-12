"""Independent exact interval test of the three-channel formula on the rotated six-ray data."""
from itertools import combinations
from pathlib import Path
import contextlib,io,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
with contextlib.redirect_stdout(io.StringIO()):
    from verify import *
def vs(u,v):
    return plus(u,mul(v,-1))
def matadd(*values):return [plus(*t) for t in zip(*values)]
def matmul(H,a):return [mul(x,a) for x in H]
def sub(H,G):return matadd(H,matmul(G,-1))
def mm(H,G):return [mix(H,x) for x in G]
def outer(y):return [mul(y,v.conj()) for v in y]
def tr(H):return sum(H[i][i].x for i in range(3))
def mv(H,u):return mix(H,u)
I=[project(j) for j in range(3)]
def bal(U):
    B=matadd(*(outer(y) for y in U))
    b=tr(B)/3
    H=sub(B,matmul(I,b))
    HH=mm(H,H)
    tau=tr(HH)
    for i,y in enumerate(U):
        d=cofactor(U[(i+1)%3],U[(i+2)%3])
        g=norm(y)-b
        gg=norm(vs([dot(v,y) for v in U],mul(project(i),b)))
        yield matadd(matmul(outer(y),b),outer(d),
                     matmul(I,(8*tau-7*gg)/21),matmul(HH,-A(1)/3),matmul(H,2*g/21))
def corrections(V):
    B=matadd(*(outer(v) for v in V))
    B2=mm(B,B)
    S0=(tr(B2)-3)/2
    adj=matadd(B2,matmul(B,-3),matmul(I,3-S0))
    D=dot(V[0],cofactor(V[1],V[2])).norm()
    hh=8*(S0+D-1)
    ff=(5*S0+14*D-9)/2
    tt=(27-21*S0-30*D)/2
    U=matmul(mm(matadd(matmul(I,3+m),matmul(B,-1),matmul(adj,L/n)),V),1/(L*m-n))
    yield U,D*hh*hh/2
    for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
        u,v,w=V[i],V[j],V[k]
        P,Q=outer(u),outer(v)
        z=dot(u,v).norm()
        H=sub(matadd(P,Q),matadd(mm(P,Q),mm(Q,P)))
        N=sub(matmul(I,1-z),H)
        def mat(E,J,K):
            R=[None]*3
            R[i],R[j],R[k]=E,J,K
            return R
        for sign,t,o in ((1,u,Q),(-1,v,P)):
            vv=mul(mv(o,t),1/x)
            e=mul(plus(t,vv),1/root(2*(1+x)))
            y=mul(vs(t,vv),sign/root(2*(1-x)))
            for eps in (-1,1):
                g=plus(mul(y,root(A(1)/2-q)),mul(w,eps*root(q)))
                y0=mul(e,1/root(2))
                yield mat(plus(y0,g),vs(y0,g),vs(mul(y,root(2*q)),mul(w,eps*root(1-2*q)))),D*ff*ff*3*z/8
        l=mul(mv(H,w),3*root(3)/2)
        e=mul(mv(sub(P,Q),w),3/root(2))
        d=mul(mv(N,w),3*root(A(3)/2)/2)
        c0=root(1-theta*theta)
        u0=vs(mul(l,c0),mul(d,theta))
        y=(9*z-1)/2
        yield mat(mul(plus(u0,e),1/root(2)),mul(vs(u0,e),1/root(2)),plus(mul(l,theta),mul(d,c0))),D*tt*tt*y*y/2
def frame():
    u,f=project(0),project(2)
    v=[u]+[[C(z0),omega*z1,C(0)] for omega in (C(1),w3,w3.conj())]+[f,f]
    eps=A(1)/100000
    t=root(1-eps*eps)
    for j in (0,1):
        v[j],v[j+4]=plus(mul(v[j],t),mul(f,eps)),vs(mul(f,t),mul(v[j],eps))
    return v
if __name__=='__main__':
    v=frame()
    out=[matmul(I,0) for i in range(6)]
    for t in combinations(range(6),3):
        for U,weight in corrections([v[i] for i in t]):
            for j,H in zip(t,bal(U)):
                out[j]=matadd(out[j],matmul(H,weight))
    print('intervals use divisor',S)
    for i,H in enumerate(out):
        vol=tr(H)
        Q=sub(I,outer(v[i]))
        # Eigenvalues on the plane. Subtract the desired surplus in advance.
        R=sub(matmul(Q,(alpha-A(1)/1000)*vol),mm(Q,mm(H,Q)))
        t=tr(R)
        d=(t*t-tr(mm(R,R)))/2
        print(i,'trace',vol,'slack trace',t,'slack plane determinant',d)
        assert vol.l>0 and t.l>0 and d.l>0
    print('all six normalized plane leakages below alpha - 1/1000')
    print('PASS')
