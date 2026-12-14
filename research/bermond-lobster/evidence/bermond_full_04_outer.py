"""E H_x H_d H_y E H_b E H_c E at ports 1,1. Python 3 with assertions."""
from random import Random
from collections import Counter

TABLE="""3460258 2 XKxYZW 5:cbb 3:y 6:c 0:x
2580436 3 XYKcbZcyW 0:x 8:c 5:bcb 3:y
2430685 3 XYKWcbbbZ 9:b 5:y 0:x 6:ccb
3460285 2 XKxYWbybZ 9:b 7:cbc 3:y 0:x
2560438 3 XYKcZbW 3:y 0:x"""
T=[]
for t in TABLE.splitlines():
    ranks,h,w,*cycles=t.split()
    T.append((tuple(map(int,ranks)),int(h),w,
              [(int(j),p) for j,p in (q.split(':') for q in cycles)]))

def incidence(a):
    r,s,t,u,v,f,g=a
    assert sorted((1,r,s,t,7,u,v,f,g))==list(range(9))
    return dict(X=(1,r,u),Y=(r,s,v),Z=(s,t,f),W=(t,7,g),
                K=(r,),x=(u,),y=(v,),b=(f,),c=(g,))

def advance(M,F,w):
    for s in w:
        U=set(F[s])
        assert len(U)==len(F[s]) and M.isdisjoint(U)
        M=M|U
        assert 0 in M
        M={i-1 for i in M if i}
    return M

def proof():
    n=0
    for A,h,W,L in T:
        F=incidence(A)
        assert 1<h<=7 and sorted(i for i in W if i.isupper())==list('KWXYZ')
        assert advance(set(),F,W)==set(range(8))
        k=W.index('K')
        assert all((i<h)==(i+t<h+k) for t,s in enumerate(W) for i in F[s])
        for j,p in L:
            assert 0<=j<=len(W) and p and set(p)<=set('xybc')
            M=advance(set(),F,W[:j])
            assert advance(M,F,p)==M
            if j<=k: assert all(i<h for s in W[:j]+p for i in F[s])
            else: assert all(i>=h for s in p+W[j:] for i in F[s])
            n+=1
    print('seeds',len(T),'cycles',n)

def choose(b,c):
    if b==c==1: return 5,{}
    if b%2==0 and c>=b//2: return 1,{'cbb':b//2}
    if b%2 and c>=2+b//2: return 2,{'bcb':b//2}
    if c%2: return 3,{'ccb':c//2}
    return 4,{'cbc':c//2}

def check(x,d,y,b,c):
    assert x>=1 and d>=0 and y>=1 and b>=0 and c>=1
    n,rep=choose(b,c)
    A,h,W,L=T[n-1]
    f=incidence(A)
    D=dict(zip('xybc',(x,y,b,c)))
    for s in D:
        rep[s]=D[s]-W.count(s)-sum(k*w.count(s) for w,k in rep.items())
    assert min(rep.values())>=0 and {w for w,k in rep.items() if k}<={w for j,w in L}
    V=['']*(len(W)+1)
    for j,w in L: V[j]+=w*rep.get(w,0)
    W=''.join(a+s for a,s in zip(V,W+' '))[:-1]
    assert Counter(W)==Counter('XYZWK')+Counter(D)
    k=W.index('K')
    g=lambda i:i+(d if i>=h else 0)
    assert g(1)==1 and g(7)==7+d
    edges=[(g(i),t) for t,s in enumerate(W) for i in f[s]]+[(h+i,k) for i in range(d)]
    assert {i for i,t in edges}==set(range(9+d))
    assert {t for i,t in edges}==set(range(len(W)))
    assert sorted(i+t for i,t in edges)==list(range(8+d+len(W)))
    return n,len(edges)

if __name__=='__main__':
    assert __debug__
    proof()
    rng=Random(884)
    cases=Counter()
    edges=0
    for b in range(100):
        for c in range(1,101):
            for x,d,y in ((1,0,1),(1,1,1),(1+rng.randrange(90),rng.randrange(90),1+rng.randrange(90))):
                i,e=check(x,d,y,b,c)
                cases[i]+=1
                edges+=e
    assert len(cases)==5
    print('cases',sum(cases.values()),'edges',edges,'split',sorted(cases.items()))
