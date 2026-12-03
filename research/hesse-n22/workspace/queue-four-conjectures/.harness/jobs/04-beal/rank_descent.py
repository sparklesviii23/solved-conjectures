"""Certify the compositum class group modulo 3 using small principal ideals."""
import itertools
import json
from math import isqrt
from harness_cache import cached_exact
from quintic_twists import norm

BOUND = 950


def primes(bound):
    return [p for p in range(2,bound+1) if all(p%d for d in range(2,isqrt(p)+1))]


def product_k(a,b):
    c=[0]*5
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            k=i+j
            c[k%5] += x*y*(2 if k>=5 else 1)
    return c


def ext_mul(x,y,p,d):
    a,b=x
    c,e=y
    return (a*c+d*b*e)%p,(a*e+b*c)%p


def evaluate(poly,x,p,d):
    v=(0,0)
    for a in reversed(poly):
        r,s=ext_mul(v,x,p,d)
        v=((r+a)%p,s)
    return v


def make_basis(ps):
    basis=[]
    for p in ps:
        if p in (2,3,5):
            continue
        d=next(i for i in range(2,p) if pow(i,(p-1)//2,p)==p-1)
        field=[(i,0) for i in range(p)]
        if p*p<=BOUND:
            field += [(i,j) for i in range(p) for j in range(1,p)]
        zroots=[x for x in field if evaluate((1,1,1),x,p,d)==(0,0)]
        for r in field:
            if r[1]>p//2 or evaluate((-2,0,0,0,0,1),r,p,d)!=(0,0):
                continue
            if not zroots or (not r[1] and zroots[0][1]):
                continue
            basis.append((p,d,r,zroots[0]))
    return basis


def add_row(basis,row,columns):
    for i in range(columns):
        v=row.get(i,0)
        if not v:
            continue
        if i not in basis:
            basis[i]={k:x*v%3 for k,x in row.items() if x%3}
            return True
        for k,w in basis[i].items():
            row[k]=(row.get(k,0)-v*w)%3
    return False


def compute(params):
    ps=primes(BOUND)
    basis=make_basis(ps)
    len_indices=len(basis)
    over={}
    for i,(p,d,r,z) in enumerate(basis):
        over.setdefault(p,[]).append((i,d,r,z))
    # Sort short coefficient vectors first. Stop as soon as the relation span is full.
    vectors=sorted(itertools.product((-1,0,1),repeat=5),key=lambda a:sum(map(abs,a)))
    squares={a:product_k(a,a) for a in vectors}
    reduced={}
    relations=[]
    unit_tests={}
    for a in vectors:
        if not any(a):
            continue
        for b in vectors:
            if not any(b):
                continue
            ab=product_k(a,b)
            h=tuple(u+v-w for u,v,w in zip(squares[a],squares[b],ab))
            n=abs(norm(h))
            if n==1:
                key=str((a,b))
                if key not in unit_tests: unit_tests[key]=(a,b)
            if n<=1 or len(reduced)==len_indices:
                continue
            m=n
            row={}
            for p in ps:
                if m%p: continue
                v=0
                while m%p==0:
                    m//=p
                    v+=1
                if p in (2,3,5): continue
                if p**v>BOUND: break
                hits=[]
                for i,d,r,z in over.get(p,[]):
                    aa,bb=evaluate(a,r,p,d),evaluate(b,r,p,d)
                    for sign,t in ((1,z),(-1,((-1-z[0])%p,(-z[1])%p))):
                        val=ext_mul(bb,t,p,d)
                        if (val[0]+aa[0])%p==0 and (val[1]+aa[1])%p==0:
                            hits.append((i,sign,2 if r[1] else 1))
                total=sum(f for _,_,f in hits)
                if any(v-total>=f for _,_,f in hits): break
                for i,s,_ in hits: row[i]=(row.get(i,0)+s)%3
            else:
                if m==1 and add_row(reduced,row.copy(),len_indices):
                    relations.append(dict(a=a,b=b,n=n,row=[[i,v] for i,v in row.items() if v]))
    return dict(basis=basis,rank=len(reduced),missing=sorted(set(range(len_indices))-set(reduced)),
                relations=relations,units=list(unit_tests.values()))


if __name__=="__main__":
    result=cached_exact(compute,{},inputs=["quintic_twists.py","harness_cache.py"])
    print(json.dumps(result))
