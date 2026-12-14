"""Finite exact stress test of the distinct-label bound. The proof covers all reals."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"qutrit-residual-compression"))
import replay
if not __debug__:raise RuntimeError('Run without -O')
def partitions(total,n,maximum):
    if n==0:
        if not total:yield ()
        return
    for a in range((total+n-1)//n,min(total,maximum)+1):
        for rest in partitions(total-a,n-1,a):yield (a,)+rest
def test(d=4):
    p=replay.Proof(dict(v="38151/50000",scale=1))
    R=F(150000,11849)-2
    assert p.ratio==R
    # Cover all exponent patterns through total degree four.
    tasks=sorted({(t,a,b) for t in range(5) for a in range(5) for b in range(a+1) if t+a+b<=4})
    bounds=[F(p.mass(e,0)) for e in tasks]
    count=0
    for z in partitions(9*d,9,3*d):
        count+=1
        pw=[[h**j for h in z] for j in range(5)]
        S=list(map(sum,pw))
        # Sum over the other two labels first, explicitly deleting the diagonal.
        for (t,a,b),B in zip(tasks,bounds):
            # Clear denominators in q_i - B u_i/9, using a factor 9*d^(t+a+b+1)*den(B).
            c=9*d*B.denominator
            h=B.numerator*d**(t+a+b)
            value=0
            for i in range(9):
                q=pw[t][i]*((S[a]-pw[a][i])*(S[b]-pw[b][i])-S[a+b]+pw[a+b][i])
                v=c*q-h*z[i]
                # After division by min s, the trace vector lies in [1,R]^9.
                value+=v*(R.numerator if v>0 else R.denominator)
            assert value<=0,(z,t,a,b,value)
    print("grid denominator",d,"sorted weight vectors",count,"marked exponents",len(tasks))
    print("all trace corners per test",2**9,"via linear maximization")
    print("PASS")
if __name__=="__main__":test()
