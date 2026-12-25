"""Checks on the universal drop estimate. Exact integers, Python 3."""
from itertools import product
from math import gcd


def val(i,p):
    e=0
    assert i>0
    while i%p==0:
        i//=p
        e+=1
    return e


def subs(t):
    x=t
    while True:
        yield x
        if not x:
            break
        x=(x-1)&t


def T(p,j):
    if p==2:
        return 2**(j-1)
    if p==3:
        return (5,12,32)[(j-2)%3]*16**((j-2)//3)
    return 2**((2*p-2).bit_length()+2*(j-2))


def diff(z):
    return [abs(a-b) for a,b in zip(z,z[1:])]


def apex(z):
    while len(z)>1:
        z=diff(z)
    return z[0]


def check():
    n=0
    for z in product(range(4),repeat=7):
        B=max(z)
        assert apex(z)!=B or set(z)<={0,B}
        n+=1
    print('maximal apex, rows tested',n)
    ps=[i for i in range(2,202) if all(i%d for d in range(2,i))]
    n=0
    for p in ps:
        for j in range(2,253):
            t=T(p,j)
            assert t<=p**j-2
            if p==2:
                continue
            assert T(p,2)>=2*p-1
            if p==3 and j>=4:
                h=next(h for h in range(1,7) if sum(val(h+d,p) for d in subs(t))%2)
            else:
                h=(j-1 if p==3 else p)
            assert T(p,j+1)>=2*t+2*h-1
            assert sum(val(h+d,p) for d in subs(t))%2
            n+=1
    print('odd time and parity checks',n)
    total=0
    for p,limit in [(2,8),(3,6),(5,4),(7,4),(11,3)]:
        for j in range(2,limit+1):
            t=T(p,j)
            for g in (j,j+1,j+4):
                m=p**g
                a=[val(i,p) for i in range(m-t,m+t+1)]
                for _ in range(t):
                    a=diff(a)
                assert max(a)<=max(1,g-j+1)
                total+=len(a)
    print('translated cells with exact root height tested',total)
    row=list(range(1,1026))
    for m in range(1,1026):
        w=row[0]
        assert all(w%(p*p)!=0 for p in ps if p*p<=m)
        if m>1 and not (m-1)&(m-2):
            kernel=1
            for p in range(2,m+1):
                if all(p%d for d in range(2,p)) and val(m,p)%2:
                    kernel*=p
            assert w==kernel
        row=[a*b//(gcd(a,b)**2) for a,b in zip(row,row[1:])]
    print('direct Z-game through row 1025 passed')


if __name__=='__main__':
    check()
