"""Uncached adversarial checks of proof.md, independent scorers on explicit words."""
import itertools
from functools import lru_cache
import json
from pathlib import Path
import random
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from monotone_design import design
ARCHIVE=Path(__file__).resolve().parent
sys.path.insert(0,str(ARCHIVE))
from rnadesign import Target,fold_count_py,fold_count_c,all_structures
from test_rnadesign import all_dotbrackets

def check_word(db,mode):
    w=design(db)
    if not db:
        assert w==''
        return 0
    tree=Target(db)
    assert tree.classify(len(db))['in_class']
    inv=dict(G='C',C='G',A='U',U='A')
    for i,j in tree.pairs:assert w[j]==inv[w[i]]
    for v,kids in tree.children.items():
        labels=[w[c] for c in kids]+([inv[w[v]]] if v!=-1 else [])
        assert len(set(labels))==len(labels)
    h=0
    positions=[]
    for c,br in zip(w,db):
        if c in 'AU':positions.append((h,c,br=='.'))
        h+=(c=='G')-(c=='C')
        if br=='.':assert c=='A'
    assert h==0
    collisions=0
    for radius in {abs(h) for h,c,d in positions}:
        stack=[]
        counts={}
        dots=set()
        us=set()
        for h,c,dot in positions:
            if abs(h)==radius:
                address=(h,tuple(sorted(counts.items())))
                if dot:dots.add(address)
                elif c=='U':us.add(address)
            elif abs(h)<radius and not dot:
                counts[h]=counts.get(h,0)+(1 if c=='A' else -1)
                if counts[h]==0:del counts[h]
                if stack and stack[-1]==(h,inv[c]):stack.pop()
                else:stack.append((h,c))
        assert not stack and not counts and dots.isdisjoint(us),(db,w,radius,dots & us)
        collisions+=len({h for h,_ in dots}&{h for h,_ in us})
    if mode in ('left','both','brute'):
        assert fold_count_py(w)==(len(tree.pairs),1),(w,db,fold_count_py(w))
    if mode in ('right','both'):
        assert fold_count_c(w)==(len(tree.pairs),1),(w,db)
    if mode=='brute':
        all_s=all_structures(w)
        mx=max(map(len,all_s))
        best=[sorted(t) for t in all_s if len(t)==mx]
        assert best==[sorted(tree.pairs)]
    return collisions

@lru_cache(None)
def component_words(n):
    rows=[]
    for h in range(2,n//2+1):
        gap=n-2*h
        # Unmarked empty terminal, marked empty terminal, or marked unary.
        rows.append('('*h+'.'*gap+')'*h)
        for ns in range(4,gap):
            for kid in component_words(ns):
                for left in range(gap-ns+1):
                    rows.append('('*h+'.'*left+kid+'.'*(gap-ns-left)+')'*h)
        for arity in (2,3):
            for word in forest(gap,arity):
                rows.append('('*h+word+')'*h)
    return rows

@lru_cache(None)
def forest(n,k):
    if k==0:return [''] if n==0 else []
    return [s+t for r in range(4,n-4*(k-1)+1) for s in component_words(r) for t in forest(n-r,k-1)]

def targets(n):
    # At a marked root, distribute all remaining dots into the ordered gaps.
    for k in range(5):yield from forest(n,k)
    if n:yield '.'*n
    for ndots in range(1,n+1):
        for x in component_words(n-ndots):
            for i in range(ndots+1):yield '.'*i+x+'.'*(ndots-i)
        for l in range(4,n-ndots-3):
            for x,y in itertools.product(component_words(l),component_words(n-ndots-l)):
                for a in range(ndots+1):
                    for b in range(ndots-a+1):
                        yield '.'*a+x+'.'*b+y+'.'*(ndots-a-b)

def arm(h,kids,mark=False):
    return '('*h+'.'*mark+''.join(kids)+')'*h

def random_db(rng,depth):
    def slot(d):
        h=rng.choice([2,2,2,3,4,5])
        typ=rng.choice([0,1] if d==0 else [0,1,2,3,4])
        if typ<=1:return arm(h,[],typ==1)
        if typ==2:
            x=slot(d-1)
            dots='.'*rng.randint(1,3)
            return '('*h+(x+dots if rng.randrange(2) else dots+x)+')'*h
        return arm(h,[slot(d-1) for _ in range(typ-1)])
    return ''.join(slot(depth) for _ in range(rng.randint(1,4)))

def main():
    nmax=18
    cases=brutes=0
    for n in range(nmax+1):
        data=list(targets(n))
        assert len(data)==len(set(data))
        if 1<=n<=12:
            direct={s for s in all_dotbrackets(n) if Target(s).classify(n)['in_class']}
            assert set(data)==direct
        for db in data:
            check_word(db,'brute' if n<=11 else 'left')
            cases+=1
            brutes+=n<=11
    print('All admissible targets of length 0..',nmax,':',cases,'passed (brute range:',brutes,').')
    named={'K6 probe':json.loads((HERE/'k6_root_probe.json').read_text())['target']}
    tip=arm(2,[])
    signed=tip+tip+arm(4,[],True)+arm(4,[tip,tip])
    named['opposite signed choices']=signed
    # Positions 13 and 29 have equal h and equal parity of b_0 but opposite
    # signed b_0. Compute the two values from the actual word.
    h=b0=0
    pair_values=[]
    for i,(c,br) in enumerate(zip(design(signed),signed),1):
        if i in (13,29):pair_values.append((h,b0,c,br))
        if h==0 and br!='.':b0+=(c=='A')-(c=='U')
        h+=(c=='G')-(c=='C')
    assert pair_values==[(3,1,'A','.'),(3,-1,'U',')')]
    for r in (3,10):
        chain='((.'*r+'))'*r
        named['three chains '+str(r)]=chain*3
    # Deliberately arrange different heights and many branching levels.
    leaves=arm(2,[],True)
    arr=[leaves]
    for _ in range(3):arr.append(arm(2,[arm(2,[arr[-1]],True)]*3))
    named['asymmetric multihub']=arr[0]+arr[1]+arr[2]+arr[3]
    for name,db in named.items():
        overlaps=check_word(db,'both' if len(db)<220 else 'right')
        print(name,len(db),'positions;',db.count('('),'pairs; verified unique; raw level collisions',overlaps)
    rng=random.Random(384117)
    choices=[random_db(rng,3) for _ in range(120)]
    overlaps=0
    for db in choices:overlaps+=check_word(db,'both' if len(db)<=150 else 'right')
    print('120 seeded mixed targets, maximum positions',max(map(len,choices)),'sum of colliding raw heights',overlaps)
    assert overlaps>0
    db='((.))'*3
    assert fold_count_py('GGACC'*3)==(6,2)
    assert check_word(db,'both')>=0
    # With a one-pair marked gray head this algorithm is inapplicable.
    try:design('(.)'*3)
    except ValueError:pass
    else:raise AssertionError('domain mutation accepted')
    print('Controls: empty target, tied repeated-GC mutation and excluded single-pair helices checked.')

if __name__=='__main__':main()
