#!/usr/bin/env python3
"""Compare the bounded box parameters with shortest-path Apéry sets on small examples."""
from itertools import combinations, product, permutations
from math import gcd
from heapq import heappop, heappush
from functools import lru_cache

@lru_cache(None)
def triple(x,y,z):
    def crit(y,x,z):
        for a in range(1,x+1):
            for b in range(1+a*y//z):
                if (a*y-b*z)%x==0:return a,(a*y-b*z)//x,b
    for X,Y,Z in permutations((x,y,z)):
        a,r,b=crit(Y,X,Z)
        d,s,c=crit(Z,X,Y)
        if c*2<=a and b<d and a*d-b*c==X and d*r+b*s==Y and a*s+c*r==Z:
            return X,Y,Z,a,d,b,c,r,s
    raise AssertionError((x,y,z))

def apery(m,rest):
    arr=[1+m*max(rest)]*m;arr[0]=0
    heap=[(0,0)]
    while heap:
        val,i=heappop(heap)
        if val!=arr[i]:continue
        for g in rest:
            j=(g+i)%m
            if val+g<arr[j]:
                arr[j]=val+g
                heappush(heap,(val+g,j))
    return arr

def tips(inp):
    # For equal triples collapse before checking dominance
    E=set(inp)
    return {t for t in E if not any(t!=v and all(a<=b for a,b in zip(t,v)) for v in E)}

if __name__=="__main__":
    counts=[0]*4
    ng=[0]*4
    max_boxes=max_edges=0
    for m,g,h,t in combinations(range(4,32),4):
        if gcd(m,g,h,t)>1:continue
        D=gcd(g,h,t)
        A=apery(m,(g,h,t))
        if any(A[u%m]!=u for u in (g,h,t)):continue
        # minimality among g,h,t
        if any(u in {v*i+w*j for i in range(u//v+1) for j in range(u//w+1)}
               for u,v,w in [(h,g,t),(t,g,h)]):continue
        M={w for w in A if all(w+u>A[(w+u)%m] for u in (g,h,t))}
        ng0=all(any(all(u+w-z>=A[(u+w-z)%m] for z in M) for w in M) for u in (m,g,h,t))
        if len(M)>3:
            assert not ng0
            continue
        counts[len(M)]+=1
        x,y,z,a,d,b,c,r,s=triple(g//D,h//D,t//D)
        Rs=((a-c-1,d-1),(a-1,d-b-1))
        R={(i,j) for i in range(a) for j in range(d) if i<a-c or j<d-b}
        assert len(R)==x
        def normal(u):
            assert u%D==0
            vals=[((u//D-i*y-j*z)//x,i,j) for i,j in R if (u//D-i*y-j*z)%x==0]
            assert len(vals)==1 and vals[0][0]>=0
            return vals[0]
        def B(v):
            e,i,j=v
            return D*(e*x+i*y+j*z)
        def tops(w):
            E,I,J=normal(w)
            tops=set()
            for k,l in product(range(4),range(6)):
                H=E-r*k-s*l
                S,T=I+a*k-c*l,J-b*k+d*l
                for (p,q),(p1,q1) in product(Rs,repeat=2):
                    U,V=min(p,S),min(q,T)
                    if H>=0 and U>=max(0,S-p1) and V>=max(0,T-q1):tops.add((H,U,V))
            tops=tips(tops)
            assert len(tops)<=11
            return tops
        boxes=tips(set().union(*(tops(w) for w in M)))
        E=set()
        for e,i,j in boxes:
            E.update(product(range(e+1),range(i+1),range(j+1)))
        assert {B(v) for v in E}==set(A) and len(E)==m
        assert all(v in E for v in [(1,0,0),(0,1,0),(0,0,1)])
        edges=set()
        for e,i,j in product(*[{0}|{u[q]+1 for u in boxes} for q in range(3)]):
            if (e,i,j) in E:continue
            if e and (e-1,i,j) not in E:continue
            if i and (e,i-1,j) not in E:continue
            if j and (e,i,j-1) not in E:continue
            edges.add((e,i,j))
            if (i,j) in R:
                val=B((e,i,j))
                v=normal(A[val%m])
                assert v in E and val>B(v) and (val-B(v))%m==0
        assert len(edges)<=1+2*len(boxes)
        max_edges=max(max_edges,len(edges))
        max_boxes=max(max_boxes,len(boxes))
        if ng0:
            ng[len(M)]+=1
    print('Minimal generator sets through 31, type 1,2,3:',counts[1:])
    print('Nearly Gorenstein by type:',ng[1:])
    print('Largest observed box count, boundary count:',max_boxes,max_edges)
