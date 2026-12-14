# Independent checks for dec14-caterpillar-runtrade.md. Python 3.10+.
from itertools import product
from functools import cache

def reduction(u):
    # x^u = 1+x. A vector is in ascending monomial order.
    xp=[]
    for n in range(13*u):
        if n<u:v=tuple(int(j==n) for j in range(u))
        else:v=tuple(a+b for a,b in zip(xp[n-u],xp[n-u+1]))
        xp.append(v)
    hit=[]
    for l in range(1,4*u):
        for d in range(l,9*u):
            for b in range(1,l):
                if all(xp[0][j]+xp[d+b][j]==xp[l][j]+xp[d][j] for j in range(u)):
                    hit.append((l,d,b))
    return hit

def small():
    for u in range(2,12):
        hits=[(2,u,1)]
        if u==3:hits+=[(3,5,1),(5,5,2),(5,8,1)]
        assert reduction(u)==hits
    print('small divisibility: 2..11')

def val(seq,X):
    return sum(X**i*c for i,c in enumerate(seq))

def Cseq(r,t,s):
    a=[0]*max(r,t+s)
    for i in range(r):a[i]+=1
    for i in range(s):a[i+t]-=1
    while not a[-1]:a.pop()
    return tuple(a)

@cache
def words(K):
    T={}
    for r in range(1,K+1):
        for t in range(1,K+1):
            for s in range(0,K-t+1):
                W=Cseq(r,t,s)
                T[W]=(val(W,-2)%(2**K),val(W,-3)%(3**K))
    return T

def local(Umax=6):
    checks=hits=0
    for u in range(2,Umax+1):
        K=7*u+1
        # Each occupancy is a positive interval and a later negative interval,
        # cut at K. Truncated or absent second intervals are included.
        W=words(K)
        for v in range(1,u):
            mu=2**K,3**K
            A=[1+x-x**u for x in (-2,-3)]
            B=[1+x-x**v for x in (-2,-3)]
            T={tuple(a*b%m for a,b,m in zip(A,y,mu)):w for w,y in W.items()}
            for g,y in W.items():
                checks+=1
                f=T.get(tuple(a*b%m for a,b,m in zip(B,y,mu)))
                if f is None:continue
                hits+=1
                if g==Cseq(2,u,1):
                    assert f==Cseq(2,v,1)
                else:
                    assert (u,v)==(3,1)
                    assert (g,f) in [(Cseq(3,5,1),(1,0,1)),(Cseq(5,5,2),(1,0,1,1))]
        words.cache_clear()
    print('asymmetric-cap modular systems tested, possible:',checks,hits)

def direct(Umax=5):
    count=0
    for u in range(2,Umax+1):
        for v in range(1,u):
            K=7*u+1
            for L in range(1,5):
                prev={}
                for blocks in product((2,4,7),repeat=L):
                    for blanks in product((K-1,K,K+6),repeat=L+1):
                        marks=set(range(u))
                        x=u
                        for r,b in zip(blocks+(v,),blanks):
                            x+=b
                            marks.update(range(x,x+r))
                            x+=r
                        M=x-1
                        def energy(t):
                            V=(t**(M+1)-1)//(t-1)
                            a=V+sum(t**j for j in marks if 0<j<M)
                            b=V+sum(t**(M-j) for j in marks if 0<j<M)
                            return a*b%((-t)**M)
                        key=M,len(marks),energy(-3),energy(-2)
                        assert key not in prev,(u,v,blocks,blanks,prev[key])
                        prev[key]=(blocks,blanks)
                        count+=1
    print('actual occupancy lists:',count)

if __name__=='__main__':
    small()
    local()
    direct()
