"""Exact finite-field spot checks of the ternary marked inverse.
Python 3.10+.  The proof in the note, not this replay, is unrestricted."""
from itertools import product,combinations
from functools import reduce
from random import Random
# F_3[x]/(x^5-x+1), test field by checking inverses.
p=243
def digits(x):
    return [(x//(3**i))%3 for i in range(5)]
def of(v):
    return sum((x%3)*3**i for i,x in enumerate(v))
def times(x,y):
    a=[0]*9
    for i,t in enumerate(digits(x)):
        for j,w in enumerate(digits(y)):
            a[i+j]+=t*w
    for i in range(8,4,-1):
        a[i-5]-=a[i]
        a[i-4]+=a[i]
    return of(a[:5])
r=range(p)
A=[[of([a+b for a,b in zip(digits(x),digits(y))]) for y in r]for x in r]
M=[[times(x,y)for y in r]for x in r]
N=[A[x][x] for x in r]
I=[0]+[M[x].index(1)for x in range(1,p)]
def add(*v):return reduce(lambda x,y:A[x][y],v,0)
def mul(*v):return reduce(lambda x,y:M[x][y],v,1)
def power(x,n):return mul(*([x]*n))
def sub(x,y):return add(x,N[y])
def inv(x):
    assert x
    return I[x]
def dot(x,y):return add(*(mul(a,b)for a,b in zip(x,y)))
def trans(X,v):
    z=[mul(x,b)for x,b in zip(X,v)]
    return [sub(add(*z),y)for y in z]
def check():
    rng=Random(512)
    P=range(4)
    count=0
    for q in range(3,p):
        X=[power(q,i)for i in P]
        if len(set(X))!=4:continue
        E,Y,C=[add(*(mul(*w)for w in combinations(X,j)))for j in range(2,5)]
        T=[z for z in r if not z or add(power(z,3),N[mul(E,z)],Y)==0]
        if len(T)!=4:continue
        nu={z:mul(*(add(z,x)for x in X),inv(N[mul(E,z)] if z else Y))for z in T}
        for z in T:
            if z:assert nu[z]==sub(z,mul(inv(E),add(mul(add(*X),z,z),mul(C,inv(z)))))
        n=rng.randrange(5,21)
        def randomvec():
            a=[0]+[rng.randrange(3)for i in range(n-1)]+[0]
            return [sub(x,y)for x,y in zip(a,a[::-1])]
        u,v=randomvec(),randomvec()
        D=[[add(mul(a,y),mul(b,x))for a,b in zip(u,v)]for x,y in zip(u,v)]
        K={(a,b,c):add(*(mul(2 if i==j else 1,D[i][j],power(a,i),power(b,j-i),power(c,n-j))
                           for i in range(n+1)for j in range(i,n+1)))for a,b,c in product(T,repeat=3)}
        def d(a,b):return K[a,a,b]
        def g(a,b,c):
            if a==b or b==c:return 0 # these entries cancel
            return mul(sub(K[a,b,c],add(d(b,a),d(b,c))),inv(mul(sub(a,b),sub(c,b))))
        def f(a,b,c):return sub(g(a,c,b),add(g(b,a,c),g(a,b,c)))
        def moment(S):
            W=[]
            for x in X:
                w=add(*(mul(*(mul(sub(N[x],z),inv(sub(a,z))) for z in T if z!=a),
                           *(add(a,t)for t in X)) for a in S))
                W.append(mul(w,inv(mul(x,*(sub(t,x)for t in X if t!=x)))))
            Z=[1]*4;L=[0]*4;R=[0]*4;U=[0]*4
            for i in range(n+1):
                if i: Z,L,R,U=[trans(X,z) for z in (Z,L,R,U)]
                U=[add(c,mul(h,add(mul(u[i],b),mul(v[i],a))),mul(h,h,u[i],v[i],z))
                   for a,b,c,h,z in zip(L,R,U,W,Z)]
                L=[add(a,mul(u[i],h,z))for a,h,z in zip(L,W,Z)]
                R=[add(a,mul(v[i],h,z))for a,h,z in zip(R,W,Z)]
            return dot(X,U)
        for b,a in combinations(T,2):
            v0=mul(sub(moment([a,b]),add(moment([a]),moment([b]))),inv(mul(2,nu[a],nu[b])))
            v1=sub(add(*(mul(nu[c],f(a,b,c))for c in T)),mul(2,d(a,b),inv(sub(b,a))))
            assert v0==v1
            if b==0:
                assert f(a,0,0)==0
                for c in T:
                    if c and c!=a:
                        assert mul(f(a,0,c),a,c)==sub(N[d(a,c)],K[a,0,c])
            count+=1
    print("verified ternary marked identities",count)
    assert count>=100
if __name__=="__main__":check()
# The following field and rank computation is the one used in B.
# F_3[x]/(x^3-x+1), test field by checking inverses.
p=27
def digits(x):
    return [(x//(3**i))%3 for i in range(3)]
def of(v):
    return sum((x%3)*3**i for i,x in enumerate(v))
def times(x,y):
    a=[0]*5
    for i,t in enumerate(digits(x)):
        for j,w in enumerate(digits(y)):
            a[i+j]+=t*w
    for i in range(4,2,-1):
        a[i-3]-=a[i]
        a[i-2]+=a[i]
    return of(a[:3])
r=range(p)
A=[[of([a+b for a,b in zip(digits(x),digits(y))]) for y in r]for x in r]
M=[[times(x,y)for y in r]for x in r]
N=[A[x][x] for x in r]
I=[0]+[M[x].index(1)for x in range(1,p)]
def add(*v):return reduce(lambda x,y:A[x][y],v,0)
def mul(*v):return reduce(lambda x,y:M[x][y],v,1)
def power(x,n):return mul(*([x]*n))
def sub(x,y):return add(x,N[y])
def inv(x):
    assert x
    return I[x]
def rank(rows):
    i=0
    for j in range(len(rows[0])):
        h=next((a for a in range(i,len(rows))if rows[a][j]),None)
        if h is None:continue
        rows[i],rows[h]=rows[h],rows[i]
        y=inv(rows[i][j])
        rows[i]=[mul(x,y) for x in rows[i]]
        for a in range(i+1,len(rows)):
            w=rows[a][j]
            rows[a]=[sub(x,mul(w,b)) for x,b in zip(rows[a],rows[i])]
        i+=1
    return i
def jet():
    V=[]
    for s in r:
        W=[add(*(power(s,i)for i in range(4)if i!=c))for c in range(4)]
        if 0 in W:continue
        G=[mul(inv(W[c]),add(*(mul(i%3,power(s,i-1))for i in range(1,4)if i!=c)))for c in range(4)]
        V.append([sub(x,G[3])for x in G[:3]])
    assert len(V)==25 and rank([x[:]for x in V])==3
    out=[rank([[mul(x,power(y,3**j))for x in v for y in v]for v in V])for j in range(3)]
    print("F27 points and first/product ranks",len(V),3,*out)
    assert out==[6,9,9]
if __name__=='__main__':jet()
