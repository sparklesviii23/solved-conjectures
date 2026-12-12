"""Center the geometric scalar moments also against the overall mean."""
from quartic import *
import sdp,quartic,solver
os.environ['Q']='2'
def extra(D):
    g=list(generate(D,0))
    n=9*(D+1)+2*(D+2)
    for e in [ZERO,U,V,UV,UU,(0,2,0),UUV,(1,2,0)]:
        for y in g[:n]:
            if all(not H.B for _,_,H in y):
                yield [(add(w,e),3,H) for w,t,H in y]
def search(D,inc,alpha,m,a,b,c,k=2):
    for e in (U4,U3,U3V,U2V2):
        if e not in E:E.append(e)
    for j,f in enumerate(extra(D)):yield ('scalar',j),0,[writefields(fields(f))]
    yield from quartic.gram(D,inc,alpha,m,a,b,c,k)
def main(v,m,a,b,c):
    P=wt.info(search(2,1,(1-v)/3,m,a,b,c))
    solver.solve([P],int(os.getenv("IT",65)))
if __name__=='__main__':main(*map(float,sys.argv[1:3]),*map(int,sys.argv[3:]))
