"""Certify arbitrary four qutrit ray contacts by cubic interpolation."""
from itertools import combinations, combinations_with_replacement, permutations
from functools import lru_cache
from pathlib import Path

K=4096
def vs(x,y,z):
    return [(-x,-y,-z),(K,-z,y),(z,K,-x),(-y,x,K)]

def cross(u):
    x,y,z=u
    return (0,-z,y,z,0,-x,-y,x,0)

def add(*matrices):
    return tuple(map(sum,zip(*matrices)))

def scale(c,M):
    return tuple(c*x for x in M)

def eye(x):
    return (x,0,0,0,x,0,0,0,x)

def mult(M,N):
    a,b,c,d,e,f,g,h,i=M
    j,k,l,m,n,o,p,q,r=N
    return (a*j+b*m+c*p,a*k+b*n+c*q,a*l+b*o+c*r,
            d*j+e*m+f*p,d*k+e*n+f*q,d*l+e*o+f*r,
            g*j+h*m+i*p,g*k+h*n+i*q,g*l+h*o+i*r)

def pd(M):
    a,b,c,d,e,f,g,h,i=M
    assert b==d and c==g and f==h
    return a>0 and a*e>b*b and (a*e-b*b)*i+2*b*c*f>a*f*f+e*c*c

records={}
for line in Path(__file__).with_name('rays.txt').read_text().splitlines():
    x,y,z,*arr=map(int,line.split())
    assert len(arr)==44 and (x,y,z) not in records
    E=[eye(0) for _ in range(4)]
    for j in range(4):
        w,*rows=arr[11*j:11*j+11]
        assert w>0
        remaining=eye(w)
        for i in range(4):
            if i==j: continue
            if rows:
                a,b,c,e,f,*rows=rows
                M=(a,b,c,b,e,f,c,f,w-a-e)
                remaining=add(remaining,scale(-1,M))
            else:
                M=remaining
            assert pd(M) and sum(M[::4])==w
            E[i]=add(E[i],M)
    records[x,y,z]=[add(eye(13*sum(m[::4])),scale(-250,m)) for m in E]

@lru_cache(None)
def term(i,a,b,c):
    # The multiplier 20 times the nominal mass is arbitrary. It acts only in the contact direction.
    x=vs(*a)[i]
    y=vs(*c)[i]
    Z=tuple(h*k for h in x for k in y)
    return add(scale(20*10**10,Z),scale(-1,mult(mult(cross(x),records[b][i]),cross(y))))

def passed(T):
    for abc in combinations_with_replacement(T,3):
        for i in range(4):
            if not pd(add(*(term(i,*p) for p in permutations(abc)))):
                return False
    return True

def split(T):
    if 2*max(sum(x*x for x in v) for v in T)<=3*K*K:
        return (1,0)
    if passed(T): return (0,1)
    i,j=max(combinations(range(4),2),key=lambda p:sum((x-y)**2 for x,y in zip(T[p[0]],T[p[1]])))
    M=tuple(x+y for x,y in zip(T[i],T[j]))
    assert all(x%2==0 for x in M) and T[i]!=T[j]
    counts=[]
    for k in (i,j):
        S=T.copy()
        S[k]=tuple(x//2 for x in M)
        counts.append(split(S))
    return add(*counts)

if __name__=='__main__':
    # ((1-sqrt(2/5))/(1+sqrt(2/5)))^2 < 13/250
    assert (237*7)**2 < 10*(2*263)**2
    print(len(records),'vertices, analytic and interpolated tetrahedra',
          split([(0,0,0),(K,0,0),(K,K,0),(K,K,K)]))
