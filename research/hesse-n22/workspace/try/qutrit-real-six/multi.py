from kernel import *
import real
orig=real.multipliers
def profile(t):
    out={Z:1}
    for i,b in enumerate(t):
        H={}
        # 0: (2-u), 1:u, 2:u^2, 3:(2-u)^2, 4:u(2-u), -1:absent
        for e,w in out.items():
            for j,c in enumerate([[2,-1],[0,1],[0,0,1],[4,-4,1],[0,2,-1],[1]][b]):
                if c:
                    v=list(e);v[i]+=j
                    push(H,{tuple(v):c},w)
        out=H
    return tuple(t),out
def mult(n,mode):
    if n==4:
        yield W4,{W4:1}
        return
    if not env('BERN'):
        yield from orig(n,mode)
        return
    for i,j,k in product(range(5),repeat=3):
        if (i>=2)+(j>=2)+(k>=2)!=1:continue
        if mode in 'TS' and j>k:continue
        yield profile([i,j,k])
def fourprofiles(n,mode):
    if n!=4:
        yield from mult(n,mode)
        return
    for t in product((-1,1),repeat=4):
        if min(t)==1 or t.count(-1)>int(env('OMIT','1')):continue
        yield profile(t)
def determinant4():
    for k in range(4):
        for J in choose(range(4),k):
            e=tuple(int(i in J) for i in range(6))
            for z,x in determinant(J,J):
                yield e,x,(-1)**k*2**(3-k)*z
def identities(h):
    rows=list(determinant4());seen=set()
    for x,ch in powers(4,h):
        for a,b in [(-1,-1)]+[(s,t) for s,t in choices(range(4),2)]:
            if ch!=(0 if a<0 else ((1<<a)^(1<<b))):continue
            for k in range(3 if a<0 else 2):
                out={}
                for e,y,c in rows:push(out,red(k,e,word(a,b,x+y)),c)
                code=tuple(sorted(out.items()))
                if not code or code in seen:continue
                seen.add(code);yield ('det',),0,[out]
def sequence(q,d):
    real.multipliers=mult
    if env('ID'):yield from identities(int(env('ID')))
    yield from extended(q,d)
    if env('OMIT'):
        real.multipliers=fourprofiles
        yield from gram(4,int(env('LATE',2)))
if __name__=="__main__":
    P=sdp.wt.info(sequence(*map(int,sys.argv[1:3])))
    solver.solve([P],int(env('IT',48)),float(env('TOL',2.e-8)))
