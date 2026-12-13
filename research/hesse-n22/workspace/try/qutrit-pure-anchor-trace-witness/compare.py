"""Check the real restriction against the generic complex geometry code."""
from point import *
import forms as F
def run():
    from fractions import Fraction
    rng=np.random.default_rng(744)
    err=err2=0.
    for t in (Fraction(0),Fraction(1,5),Fraction(3,8),Fraction(1,2)):
        x=float((2*t/(1+t*t))**2)
        r=[x,x,-1.,0.]
        Q,A,C,_=setupSOC(r,'sc')
        rows=np.vstack(A[2:])
        q=unpack(objective(r,Q))
        for _ in range(12):
            X=rng.integers(-5,6,size=19).tolist()
            G=list(F.generate(t,X));U=[]
            for n in F.dims:
                M=rng.normal(size=(n,n))
                U.append((M+M.T)/2 if n>1 else float(M[0,0]))
            T=unpack(pack(U)@rows)
            v=sum(float(a)*b for a,b in zip([u for g in G for u in g],np.concatenate([np.atleast_1d(z).ravel()for z in U])))
            v/=float(F.D0**2*(1+t*t)**4)
            err=max(err,abs(v-X@T@X))
            err2=max(err2,abs(float(F.score(t,X))-X@q@X))
    print("plane, binary, ternary and trace products",err)
    print("435-term score",err2)
    assert max(err,err2)<1.e-8
if __name__=="__main__":run()
