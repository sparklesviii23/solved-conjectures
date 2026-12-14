from collections import Counter
from itertools import combinations, permutations
from math import comb

R = ['123/132','132/213','213/231','213/312','231/321','231/312',
     '123/231','132/321','123/321']
T = sorted({p for pair in R for p in pair.split('/')})
B = {p: 1 << i for i,p in enumerate(T)}

def compositions(n):
    if n == 0:
        yield ()
    for a in range(1,n+1):
        for suffix in compositions(n-a):
            yield (a,) + suffix

def formula(pair,n,r):
    if not n:
        return Counter({0:1})
    if pair == R[0]:
        return Counter(sum(a+int(b>1)>r for a,b in zip(c,c[1:]))
                       + (sum(max(a-2,0) for a in c) if not r else 0)
                       for c in compositions(n))
    if pair == R[1]:
        return Counter(sum(a+b-1>r for a,b in zip(c,c[1:]))
                       for c in compositions(n))
    if pair == R[2]:
        if not r or n==1:
            return Counter({k:comb(n-1,k) for k in range(n)}) if not r else Counter({0:1})
        m=max(1,n-r)
        return Counter({k:2**(n-1-m)*comb(m+1,2*k+1) for k in range(m//2+1)})
    if pair == R[3]:
        return Counter(sum(a>r for a in c) for s in range(n) for c in compositions(s))
    if pair == R[4]:
        return Counter(sum(a-1>r for a in c) for c in compositions(n))
    if pair == R[5]:
        return Counter({k:comb(n-1,k) for k in range(n)}) if not r else Counter({0:2**(n-1)})
    if pair == R[6]:
        if not r:
            return Counter({n-1:1, n-2:comb(n,2)}) if n>=2 else Counter({0:1})
        hit=comb(max(n-r,0),2)
        return +Counter({0:1+comb(n,2)-hit,1:hit})
    if pair == R[7]:
        hit=comb(n,2)-comb(min(n,r+1),2)
        return +Counter({0:1+comb(n,2)-hit,1:hit})
    table={1:[{0:1}],2:[{0:1,1:1},{0:2}],
           3:[{1:4},{0:2,1:2},{0:4}],
           4:[{1:2,2:2},{0:1,1:2,2:1},{0:2,1:2},{0:4}]}
    return Counter(table[n][min(r,len(table[n])-1)]) if n<=4 else Counter()

def rep(pair):
    rc='/'.join(sorted(''.join(str(4-int(x)) for x in p[::-1]) for p in pair.split('/')))
    return pair if pair in R else rc

def main():
    pairs=['/'.join(pair) for pair in combinations(T,2)]
    cases=0
    inspected=0
    for n in range(10):
        triples=list(combinations(range(n),3))
        masks=[sum(B[p] for p in pair.split('/')) for pair in pairs]
        counts=[[Counter() for r in range(n+1)] for pair in pairs]
        for perm in permutations(range(n)):
            inspected+=1
            seen=0
            for i,j,k in triples:
                a,b,c=perm[i],perm[j],perm[k]
                seen |= (B['123'] if b<c else B['132'] if a<c else B['231']) if a<b else (B['213'] if a<c else B['312'] if b<c else B['321'])
                if seen==63:
                    break
            if seen==63:
                continue
            drops=[a-b for a,b in zip(perm,perm[1:])]
            hits=[sum(d>r for d in drops) for r in range(n+1)]
            for mask,rows in zip(masks,counts):
                if not seen & mask:
                    for row,k in zip(rows,hits):
                        row[k]+=1
        for pair,rows in zip(pairs,counts):
            for r,row in enumerate(rows):
                expected=formula(rep(pair),n,r)
                assert row==expected,(pair,n,r,row,expected)
                cases+=1
    print(f'{cases} exact comparisons; {inspected} permutations inspected.')

if __name__=='__main__':
    main()
