"""Multiply a rational conditional potential by a positive local denominator."""
from quartic import *
import sdp,quartic
os.environ['Q']='2'
def multiply(y,terms,rho):
    t=list(terms)
    for e in y:
        t+= [(add(w,e),i,v*rho) for w,i,v in t]
    return t
def rational(D,inc,rho):
    g=list(generate(D,inc));n=9*(D+1)+(2+inc)*(D+2);l=3+3*inc
    for e in [ZERO,U,V,UV,UU,(0,2,0)]:
        for term in g[:n]:
            yield multiply([W],[(add(w,e),i,H) for w,i,H in term],rho)
    for term in g[4*n:4*n+2*l]:
        yield multiply([V,W],term,rho)
    for term in g[4*n+2*l:]:
        yield multiply([U,V,W],term,rho)
def rationalgram(D,inc,alpha,m,a,b,c,k=0):
    for e in (U4,U3,U3V,U2V2):
        if e not in E:E.append(e)
    for j,term in enumerate(rational(D,inc,F(os.getenv("RHO","1")))):
        yield ('rat',j),0,[writefields(fields(term))]
    for key,n,z in quartic.gram(D,inc,alpha,m,a,b,c,k):
        if n>0:yield key,n,z
sdp.gram=rationalgram
if __name__=='__main__':run(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
