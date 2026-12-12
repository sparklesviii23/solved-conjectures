"""Translate candidate data to explicit rows and minors. This file is optional for replay."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'qutrit-four-kernels'))
from verifyk import *
from itertools import permutations,product,combinations
def facets():
    # Weight products. Positive index = u, negative index = 3-u, one-based.
    def gen(tags):
        acc={ZERO:1}
        for t in tags:
            ne={}
            for e,h in acc.items():
                a=add(e,(U,V,W)[abs(t)-1])
                four.push(ne,a,h if t>0 else -h)
                if t<0:four.push(ne,e,3*h)
            acc=ne
        return tuple(sorted(acc.items()))
    return {gen(x):x for t in range(5) for x in product((1,2,3,-1,-2,-3),repeat=t) if tuple(sorted(x))==x}
def lower(it,n):
    return [next(it) for i in range(n*(n+1)//2)]
def small(data):
    fac=facets()
    geom={tuple(sorted(g.items())):sub for sub,g in [((),one),((0,1,2),det)]+[((i,j),one-G[i,j]*G[j,i]) for i,j in combinations(base,2)]}
    edges=(1,4,6,9,8,2)
    it=iter(data['gram'])
    for md,i,j,co,poly,d in verify3.specs(data):
        f=fac[tuple(sorted((b,a) for a,b in co))]
        for kind,g,rows in blocks(d,md=='R'):
            sub=geom[tuple(sorted(g.items()))]
            tr=[]
            for e in poly:
                for _,a,x in rows:
                    factors=[u+1 for u,n in enumerate(e) for _ in range(n)]
                    exp=[t for t,h in zip(edges,x) for _ in range(h)]
                    if a is None:vec=()
                    else:
                        v='XYZ'.index(a)
                        vec=(v,) if kind=='vec' else ((v+1)%3,(v+2)%3)
                    tr.append([factors,vec,exp])
            yield [md,i,j,f,sub,tr,lower(it,len(tr))]
    assert next(it,None) is None
def large(data,d):
    it=iter(data['gram4'])
    for md,k,rows in split.pieces(d,0):
        yield [md,(),rows,lower(it,len(rows))]
    assert next(it,None) is None
    it=iter(data['minor'])
    for md,k,sub,g in minor_lists(d):
        yield [md,sub,[[(1,t)] for t in g],lower(it,len(g))]
    assert next(it,None) is None
def ker(data,d):
    it=iter(data['kernel'])
    for md,k,e,g in kernel_lists(d):
        yield [md,e,g,lower(it,len(g))]
    assert next(it,None) is None
def identities(d):
    m=2*d+1
    for a,b in product(combinations(range(4),3),repeat=2):
        charge=tuple((i in a)-(i in b) for i in range(4))
        for x,t in four.mons(m-3):
            if t==charge:yield a,b,x
    for x,t in four.mons(m-4):
        if not any(t):yield four.V4,four.V4,x
def zeros(data,d):
    seen=set()
    it=iter(data['zero'])
    for (a,b,x),(name,L) in zip(identities(d),four.rels(2*d+1),strict=True):
        for k in range(2 if len(a)==3 else 3):
            C={}
            for s,M in L:four.push(C,four.canon(k,M),s)
            if not C:continue
            u=tuple(sorted(C.items()));v=tuple((q,-z) for q,z in u)
            if u in seen or v in seen:continue
            seen.add(u)
            yield [k,a,b,x,next(it)]
    assert next(it,None) is None
def export(src,dst):
    c=load(src);d,al,lo,hi=plain(c)
    assert c['dims'][0]==2 and len(c['z'])==290
    out={k:c[k] for k in ('contacts','v','scale','z','transfer','harmonic')}
    out.update(triples=list(small(c)),quartets=list(large(c,d)),kernels=list(ker(c,d)),zeros=list(zeros(c,d)))
    for k in ('cap','rad','average','hz'):out[k]=c[k]
    it=iter(c['hgram']);out['hgram']=[lower(it,len(rows)) for md,i,j,f,sub,rows,_ in out['triples'] if md=='S']
    assert next(it,None) is None
    for k in ('triples','quartets','kernels','zeros','transfer','harmonic','hz','hgram','average'):print(k,len(out[k]))
    with open(dst,'wb') as f:f.write(gzip.compress(json.dumps(out,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__':export(*sys.argv[1:])
