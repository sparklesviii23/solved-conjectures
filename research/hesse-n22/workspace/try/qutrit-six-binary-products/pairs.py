"""One binary test as an operator multiplier, and mixed adjugate products."""
from program import *
import program as base
env=os.getenv

# Operators encoded by scalar, matrix word, product of scalar traces.
@memo(None)
def matrix(key):
    mode=key[0];i=key[1]
    if mode=='S':return [(1,(A[i],),())]
    if mode in '+-':
        return [(c,m,p) for c,m,p in (
            (1 if mode=='+' else -1,(A[i],),()),
            (-1,(),((LAMBDA[i],),)),(1,(i,),((LAMBDA[i],),)))] + (
              [(1,(),((A[i],),)),(-1,(i,),((A[i],),))] if mode=='-' else [])
    j=key[2]
    assert mode=='B' and i!=j
    return [(1-2*al,(),((A[i],),)),(-al,(),((A[j],),)),(1,(A[j],),()),(-1,(A[i],),())]

def compound(p,q):
    # Coefficient of t in adj(p+t*q)
    for c,u,m in p:
        for d,v,n in q:
            f=m+n
            yield c*d,u+v,f
            yield c*d,v+u,f
            yield -c*d,u,f+(v,)
            yield -c*d,v,f+(u,)
            yield c*d,(),f+(u,v)
            yield -c*d,(),f+(u+v,)

def mate(p,q):
    for c,u,m in p:
        for d,v,n in q:
            yield c*d,u+v,m+n

def monomial(c,word,t):
    e=()
    for tr in t:
        z,y=path(tr)
        c*=z;e+=y
    return c,word,e
def products():
    pairs=[('B',i,j) for i,j in permutations(range(3),2)]
    pure=[(a,i) for a in '+-' for i in range(3)]
    p=matrix(pairs[0])
    yield ('mate',),list(mate(p,matrix(('B',1,0))))
    for j in pairs+pure:
        yield ('adj',j),list(compound(p,matrix(j)))
    if env('ALL'):
        for i,j in combinations_with_replacement(pure,2):
            yield ('adj2',i,j),list(compound(matrix(i),matrix(j)))
def emit(vec,q,e):
    y={}
    for c,m,g in vec:
        for a,b,h in q:
            collect(0,e,(m+b,),g+h,c*a,y)
    return y
def grams(rows,fn):
    cols=[]
    for i,x in enumerate(rows):
        for j,y in enumerate(rows[:i+1]):
            col=fn(x,y)
            if i!=j:col={k:2*z for k,z in col.items()}
            cols.append(col)
    return cols
def compress(terms):
    z=defaultdict(int)
    for v,m,t in terms:
        s,u,f=monomial(v,m,t)
        z[u,tuple(sorted(f))]+=s
    return [(v,*k) for k,v in z.items() if v]
def operator_tests():
    degree=int(env('ADJ',3))
    if degree:
        for kind in env('AV','vs'):
            for tag,poly in products():
                p=compress(poly)
                for e in centers():
                    for charge,rows in reps(3,degree,kind).items():
                        def entry(x,y):
                            return emit(p,list(kraus(x,y,-1,kind)),e)
                        cols=grams(rows,entry)
                        if any(cols):yield ('quadratic',tag,e,charge),len(rows),cols
def binary_multiplier():
    degree=int(env('BP',3))
    if not degree:return
    for i,j in permutations(range(3),2):
        c=compress(matrix(('B',i,j)))
        for md in env('BOPS','TBS+-'):
            for e in centers():
                for charge,rows in reps(3,degree,'p').items():
                    def entry(x,y):
                        out={}
                        a,f=x;b,h=y
                        g=f+conj(h)
                        left=(a,) if a else ()
                        right=(b[::-1],) if b else ()
                        for z,word,t in c:
                            push(out,clause(md,0,1,e,left+word+right,tuple(sorted(t+g))),z)
                        return out
                    cols=grams(rows,entry)
                    if any(cols):yield ('multiply',md,i,j,e,charge),len(rows),cols

standard=base.extras
def augmented():
    yield from standard()
    yield from operator_tests()
    yield from binary_multiplier()
base.extras=augmented
if __name__=="__main__":go(*map(int,sys.argv[1:]))
