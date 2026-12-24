# r2r_atoms.py: for each core (R) block, compute atoms of the block monoid,
# compare with rank, and print one binomial relation between atoms with disjoint supports.
import sys
from fractions import Fraction
from functools import lru_cache
from itertools import combinations

def parse(fn):
    groups=[]; cur=None; blk=None
    for line in open(fn):
        t=line.split()
        if not t: continue
        if t[0]=='B':
            s=line[2:].strip()
            i=s.index(']')
            degs=eval(s[:i+1]); flags=eval(s[i+1:].strip().replace('true','True').replace('false','False'))
            blk={'degs':degs,'nonmon':flags,'mons':[]}; cur['blocks'].append(blk)
        elif t[0]=='M':
            blk['mons'].append(tuple(eval(line[2:])))
        else:
            cur={'id':(int(t[0]),int(t[1])),'lab':t[2],'name':' '.join(t[3:]),'blocks':[]}; groups.append(cur)
    return groups

def rank(vs):
    rows=[list(map(Fraction,v)) for v in vs]; r=0
    if not rows: return 0
    n=len(rows[0])
    for c in range(n):
        p=next((i for i in range(r,len(rows)) if rows[i][c]!=0),None)
        if p is None: continue
        rows[r],rows[p]=rows[p],rows[r]
        for i in range(len(rows)):
            if i!=r and rows[i][c]!=0:
                f=rows[i][c]/rows[r][c]; rows[i]=[a-f*b for a,b in zip(rows[i],rows[r])]
        r+=1
    return r

def atoms_of(gens):
    gens=sorted(set(g for g in gens if any(g)),key=sum)
    @lru_cache(None)
    def inM(v):
        if not any(v): return True
        return any(all(a<=b for a,b in zip(g,v)) and inM(tuple(b-a for a,b in zip(g,v))) for g in gens)
    at=[]
    for m in gens:
        dec=False
        for g in gens:
            if g!=m and all(a<=b for a,b in zip(g,m)) and inM(tuple(b-a for a,b in zip(g,m))):
                dec=True;break
        if not dec: at.append(m)
    return at

def relation(at):
    # find a minimal dependent subset and integer dependency
    n=len(at)
    for k in range(2,n+1):
        for S in combinations(range(n),k):
            vs=[at[i] for i in S]
            if rank(vs)==k-1 and all(rank([at[j] for j in S if j!=i])==k-1 for i in S):
                # solve dependency: kernel of matrix with columns vs
                m=len(vs[0]); M=[[Fraction(vs[j][i]) for j in range(k)] for i in range(m)]
                # gaussian elimination to find kernel vector
                piv=[];r=0
                for c in range(k):
                    p=next((i for i in range(r,m) if M[i][c]!=0),None)
                    if p is None: continue
                    M[r],M[p]=M[p],M[r]
                    M[r]=[x/M[r][c] for x in M[r]]
                    for i in range(m):
                        if i!=r and M[i][c]!=0:
                            f=M[i][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
                    piv.append(c); r+=1
                free=[c for c in range(k) if c not in piv][0]
                x=[Fraction(0)]*k; x[free]=Fraction(1)
                for i,c in enumerate(piv): x[c]=-M[i][free]
                from math import lcm
                L=lcm(*[f.denominator for f in x]); x=[int(f*L) for f in x]
                lhs=[(x[j],vs[j]) for j in range(k) if x[j]>0]
                rhs=[(-x[j],vs[j]) for j in range(k) if x[j]<0]
                return lhs,rhs
    return None

for g in parse(sys.argv[1]):
    if g['lab']!='R': continue
    for b in g['blocks']:
        at=atoms_of(b['mons']); rk=rank(b['mons'])
        rel=relation(at) if len(at)>rk else None
        print(g['id'],g['name'],'deg',b['degs'],'nonmon',[i for i,f in enumerate(b['nonmon']) if f],
              'rank',rk,'atoms',len(at),'REL',rel)
