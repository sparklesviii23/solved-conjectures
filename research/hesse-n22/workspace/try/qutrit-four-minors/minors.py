"""Extra Gram blocks multiplied by principal determinants."""
from itertools import combinations,permutations
from fractions import Fraction as F
import four,split,os,sys
def factors(kind,count):
    if kind=='T':G=[(0,1,2,3),(0,2,1,3)]
    elif kind=='S':G=four.S4[0]
    else:G=[(0,1,2,3),(0,1,3,2)]
    for h in count:
        for subset in combinations(four.V4,h):
            if subset!=min(tuple(sorted(r[i] for i in subset)) for r in G):continue
            yield subset,tuple(four.detterms(subset,subset))
def extra(kind,d,sub,level):
    if kind=='T':ps=[(0,1,2,3),(0,2,1,3)]
    elif kind=='S':ps=four.S4[0]
    else:ps=[(0,1,2,3),(0,1,3,2)]
    ps=[r for r in ps if sorted(r[i] for i in sub)==list(sub)]
    for k in ('col','nor','sca'):
        if k=='sca' and level<2:continue
        for g in four.generator(k,d-len(sub)//2-(1 if len(sub)%2 and k!='sca' else 0)):
            a,x=g[0]
            key=tuple(y+(1 if k=='col' else -1)*(i in a) for i,y in enumerate(four.charge(x)))
            if key!=min(tuple(key[r[i]] for i in four.V4) for r in ps):continue
            yield k,g
def gm(d,inc,alpha,m,hi):
    yield from split.gram(d,inc,alpha,m,hi)
    level=int(os.getenv("MINORS",1))
    for kind in os.getenv("KINDS",'TBS'):
        for sub,fac in factors(kind,(2,3)):
            for k,gen in extra(kind,d,sub,level):
                cols=[]
                for a,b1 in enumerate(gen):
                    for j,b2 in enumerate(gen[:a+1]):
                        C={}
                        for s,(u,v,x) in four.pair(k,b1,b2):
                            for q,y in fac:
                                z=four.mon(u,v,x+y)
                                four.emit(C,kind,z,(1+(a!=j))*s*q,alpha,m,hi)
                        cols.append(C)
                yield (kind,k,sub),len(gen),cols
four.qgram=gm
if __name__=='__main__':
    from fit import fit
    fit(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
