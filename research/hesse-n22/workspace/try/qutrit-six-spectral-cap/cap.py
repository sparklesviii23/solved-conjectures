"""Add S blocks for the upper spectral bound on each two-dimensional cost."""
import together as t
from together import *
C=Q(os.getenv('CAP','.65'))
assert Q(1,2)<=C<=1
@memo(None)
def complement(m,i):
    a,b,x=m
    if a<0:return [(2,m)]
    if i in (a,b):return []
    return [(1,unit(canon(-1,-1,x+((b,a),)))),(-1,canon(-1,-1,x+((b,i),(i,a))))]
def spectrum(H,e,mode,i,j,alpha,M,inc):
    if mode!='S':return t.triple(H,e,mode,i,j,alpha,M,inc)
    d={}
    for c,u in words(H):
        push(d,operation('S',i,j,u,e,alpha),-c)
        for k,r in complement(u,i):
            push(d,operation('S',i,j,r,e,alpha),c*C*k)
    return d
def setup():
    t.start()
    sdp.scatter=spectrum
def run(d,a,b,c):
    setup()
    alpha=(1-Q(os.getenv('VIS','.79313')))/3
    P=sdp.wt.info(t.blocks(d,a,b,c,alpha))
    solver.solve([P],int(os.getenv('IT',45)),float(os.getenv('TOL',2.e-8)))
if __name__=='__main__':run(*map(int,sys.argv[1:5]))
