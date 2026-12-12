"""Products of weights and angular blocks with five or six distinct labels."""
import together as t
from together import *
def simple(n,d,mode,charge,minlen):
    for k,c,rows in raw.reps(n,d,mode,charge,1):
        rows=[(v,e) for v,e in rows if all(a!=b for a,b in e)]
        if len(rows)<minlen:continue
        yield k,c,rows
@memo(None)
def col(n,k,mode,u,v,alpha,e):
    y={}
    for s,w in productrows(k,u,v):
        push(y,operation(mode,0,1,w,e,alpha),s)
    return y
def allslots(n,d,alpha,mode,charge=2,minlen=1):
    e=(1,)*n
    for k,c,rows in simple(n,d,mode,charge,minlen):
        cols=[]
        for i,u in enumerate(rows):
            for j,v in enumerate(rows[:i+1]):
                r=col(n,k,mode,u,v,alpha,e)
                cols.append(r if i==j else {s:2*w for s,w in r.items()})
        yield ('weight',mode,n,k,c),len(rows),cols
def harmonic():
    import spherical as s
    for key,rows in s.blocks2():
        cols=[]
        for i,u in enumerate(rows):
            for j,v in enumerate(rows[:i+1]):
                r={}
                for p,q in ([(u,v),(v,u)] if i!=j else [(u,v)]):
                    for e,z,H in s.terms(key,p,q):
                        push(r,triple(H,e,'S',z,0,0,.4,0),1)
                cols.append(r)
        yield ('harm',key),len(rows),cols
def gen(alpha):
    yield from old(alpha)
    if os.getenv('ANG'):yield from harmonic()
    for spec in os.getenv('MANY','54').split(','):
        if not spec:continue
        n,d=map(int,spec)
        for mode in os.getenv('MASK','TBSR'):
            yield from allslots(n,d,alpha,mode,int(os.getenv("CHARGE",2)),int(os.getenv("MINLEN",1)))
def inject(d,a,b,c,alpha):
    for key,n,cols in base(d,a,b,c,alpha):
        if key==('target',):
            count=int(os.getenv("OBJECT",1))
            yield key,n,[reduced(0,pad((1,)*count),I)]
        else:yield key,n,cols
old=t.more_raw
base=t.blocks
if __name__=='__main__':
    t.more_raw=gen
    t.blocks=inject
    go(*map(int,sys.argv[1:5]))
