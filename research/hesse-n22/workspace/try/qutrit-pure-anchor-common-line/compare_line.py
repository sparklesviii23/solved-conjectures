from real import vertex,bind,time
from search import row,eval2
from point import setupSOC,objective,residual,np
from field import L
def trial():
    rng=np.random.default_rng(128)
    err=0.
    for sign in (-1,1):
        for x,y in [(0.,0.),(.5,.3),(.25,.125),(.5,.5),*rng.random((16,2))/2]:
            r=row(sign,x,y)
            Q,A,C,_=setupSOC(r,'sc');q=objective(r,Q)
            G=np.vstack(A[2:])
            for k in range(3):
                V=[];z=[]
                for n in L.dims:
                    S=rng.integers(-70,71,size=(n,n))
                    S=S+S.T
                    V.append(S/100 if n>1 else float(S[0,0])/100)
                    z.extend((S*(L.scale//100)).ravel().tolist())
                M=eval2(bind(sign,z),x,y)
                T=residual(q,G,V)-np.eye(19)/L.margin
                err=max(err,np.max(abs(M-T)))
    print("full matrix comparison at 40 geometries with 120 multiplier lists",err)
    assert err<1.e-10
if __name__=="__main__":trial()
