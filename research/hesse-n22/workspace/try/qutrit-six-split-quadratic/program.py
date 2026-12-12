"""Quadratic orbit fit with the normalized linear model as a subcone."""
from products2 import *
import together as t
from together import sdp,solver
@memo(None)
def convert(w):
    k,e,a,b,x=w
    if k==2:
        assert a==-1
        return evaluate(2,e,(),x)
    op=A[0] if k==0 else H
    g=x+((b,op,a),) if a!=-1 else x+(closed((op,)),)
    return reduce(k,e,norm(g))

def lift(col):
    z={}
    for w,c in col.items():push(z,convert(w),c)
    return z

def varcut():
    # normalized sum u_i s_i = 9
    # if sum u_i beta_i s_i >= 9b then
    # sum u_i (2 tr(A_i^2) - s_i^2) >= 9 b^2
    b=os.getenv('BIAS')
    if b is None:return
    q=Q(b)
    test=[(2,((A[0],A[0]),)),(-1,((A[0],),(A[0],)))]
    z=scalar(test,exp(1))
    push(z,evaluate(0,E,()),-9*q*q/N)
    yield ('bias',),1,[z]

def extras():
    def avgcap(b,sg):
        # sg=+1 when mean smaller eigenvalue >= b.
        z=scalar(low(0),exp(1))
        push(z,evaluate(0,E,()),-9*Q(b)/N)
        yield ('price',b,sg),1,[{k:sg*v for k,v in z.items()}]
    if os.getenv("HI"):yield from avgcap(os.environ["HI"],-1)
    if os.getenv("LO"):yield from avgcap(os.environ["LO"],1)
    if os.getenv("MOMENT"):
        m=Q(os.environ["MOMENT"])
        z=scalar(squareprice(0),exp(2))
        push(z,evaluate(0,E,()),-9*m/N)
        yield ('mom',),1,[{k:-v for k,v in z.items()}]
    if os.getenv("DECOMP","1")=="1":
        small=tuple(dict.fromkeys([E,exp(1),exp(1,1),exp(1,1,1)]))
        for mode in "+-hb":
            for e in small:
                kind="v" if mode in "+-" else "s"
                yield from cp(3,int(os.getenv("DEG",5)),mode,-1,kind,e,2,1)

def blocks(d,a,b,c,h):
    t.start()
    for key,n,cols in t.blocks(d,a,b,c,al):
        if key==('target',):
            yield key,0,[evaluate(0,E,())]
        else:
            yield key,n,[lift(y) for y in cols]
    if h:yield from library(3,h)
    if os.getenv('COV','1')=='1':yield from covariance(3)
    if os.getenv('PROD','1')=='1':yield from products(3)
    yield from varcut()
    yield from extras()

def go(*args):
    data=blocks(*args)
    if os.getenv("COUNT"):
        C,B,s,keys,sc,tr,ids=sdp.wt.assemble(data)
        print(C.shape,B.shape,B.nnz,Counter(x[0] for x in keys))
        print(Counter((k,sum(stats(g)[1])) for k,e,g in ids))
        return
    P=sdp.wt.info(data)
    solver.solve([P],int(os.getenv('IT',45)),float(os.getenv('TOL',2.e-8)))
if __name__=="__main__":go(*map(int,sys.argv[1:]))
