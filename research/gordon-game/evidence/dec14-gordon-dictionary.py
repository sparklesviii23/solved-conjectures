"""Counterplay against a fixed Gordon reply dictionary.
Python 3 standard library only. Run with assertions enabled.
Return the legal White inputs, including the last one forcing invalid f.
No attempt to defeat history-dependent Black play.
"""
from collections import defaultdict
from math import isqrt
from random import Random

def check(p,T,R,f,letters):
    T=set(T); R=set(R)
    assert letters
    for i,d in enumerate(letters):
        assert d in f and d not in T|R
        b=f[d]; q=(d+b)%p
        if b in T or b==d or q in R:
            assert i+1==len(letters)
            return True
        T.update((d,b))
        R={0,-b%p}|{(u-q)%p for u in R}
    raise AssertionError("letter sequence did not refute f")

def refute(p,T,R,f):
    T=set(T); R=set(R); E=set(f)
    assert p>2 and all(p%i for i in range(2,isqrt(p)+1))
    assert 0 in T and 0 in R and len(T)==len(R)>=2
    assert not E&(T|R)
    assert all(0<=u<p for u in T|R|E|set(f.values()))
    t=len(T);g=p-len(E);h=g+t+2
    assert p>=max(g+5*t*t+24*t+30,(t+11)*h+2*t*t+1)
    q={d:(d+f[d])%p for d in E}
    class Refuted(Exception):
        pass
    why='first-round'
    def step(state,d):
        labels,used,old=state
        assert len(labels)<h and d in E and d not in used|old
        b=f[d]; z=q[d]
        if b in used or d==b or z in old:
            raise Refuted(labels+[d])
        return labels+[d],used|{d,b},{0,-b%p}|{(u-z)%p for u in old}
    root=([],T,R)
    def available(st,c):
        return c not in st[1] and c not in st[2]
    def contacts(U):
        rev=defaultdict(list)
        for a in U: rev[f[a]].append(a)
        for a in U:
            b=f[a]
            for d in rev[a]+rev[b]:
                if d!=a and d!=b:
                    return a,d
    def groups(U):
        M=defaultdict(list)
        for d in U:M[q[d]].append(d)
        return M
    try:
        for d in E:step(root,d)
        why="contact"
        U=E
        if (problem:=contacts(E)):
            a,d=problem
            first=step(root,a)
            if available(first,d): step(first,d)
            for c in E:
                if not available(first,c) or c==d or f[c] in (d,-d%p):
                    continue
                if (q[c]+d)%p not in first[2]:
                    step(step(first,c),d)
            # A large fiber of f itself gives an even earlier violation.
            rev=groups(())
            for c in E:rev[f[c]].append(c)
            for v in rev.values():
                if len(v)>t+2:
                    st=step(root,v[0])
                    step(st,next(c for c in v if available(st,c)))
            why="repeated"
            M=groups(E); Q=max(M,key=lambda z:len(M[z]))
            assert len(M[Q])>=5*t+11
            U=E-{(-i*Q)%p for i in range(1,t+2)}
            if (problem:=contacts(U)):
                a,d=problem; st=step(root,a)
                j=next(i for i in range(t+3) if (d+i*Q)%p not in st[2])
                for i in range(1,j+1):
                    c=next(c for c in M[Q] if available(st,c)
                         and c!=d and f[c] not in (d,(-d-(j-i)*Q)%p))
                    st=step(st,c)
                step(st,d)
        why="sumset"
        backward={f[d]:d for d in U}
        assert len(backward)==len(U)
        M=groups(U); gp=p-len(U)
        S={0:()}
        for i in range(1,gp+1):
            A=[z for z,vals in M.items() if len(vals)>=t+4*i]
            if not A:break
            oldS=list(S.items())
            for z in A:
                for v,seq in oldS:
                    x=(z+v)%p
                    if x in S: continue
                    S[x]=seq+(z,)
                    if (-x)%p in backward:
                        st=step(root,backward[(-x)%p])
                        for Z in S[x]:
                            c=next(c for c in M[Z] if available(st,c))
                            st=step(st,c)
                        raise AssertionError
        assert len(M)>2*t+6
        why="single"
        good=[]
        for z,group in M.items():
            b=-z%p
            if b not in backward:continue
            a=backward[b]
            for d in group:
                if d in (a,b):continue
                u=next(u for u in U if u not in (a,d)
                    and f[u] not in (a,d,-a%p,(-d-a-b)%p)
                    and (q[u]+a)%p not in R and (q[u]+d+a+b)%p not in R)
                step(step(step(root,u),a),d)
            if b in U:
                assert set(group)=={b,(2*z)%p}
                if not any((v+3*z)%p in R for v in R):good.append(z)
        why="double"
        assert len(good)>gp+4
        z=good[0]
        r=next(r for r in good if (-z-r)%p in backward and r!=z
               and (r+3*z)%p and (3*r+z)%p and (2*r+z)%p)
        a=backward[(-z-r)%p]; st=step(root,a)
        for Z in (z,r):
            st=step(st,next(d for d in M[Z] if available(st,d)))
    except Refuted as exc:
        letters=exc.args[0]
        assert len(letters)<=h and check(p,T,R,f,letters)
        return why,letters
    raise AssertionError

if __name__=="__main__":
    rng=Random(23)
    count=defaultdict(int)
    for p,L in ((163,0),(197,2),(251,6),(503,24)):
        for r in (2,3,4,5,(p+1)//2,p-2):
            T={0,1,r};R={0,-r%p,(-1-r)%p}
            D=set(range(p))-T
            E=D-R
            E=E-set(rng.sample(sorted(E),L))
            for it in range(18):
                high=rng.choice(sorted(set(range(1,p))-R))
                f={}
                for x in E:
                    candidates=[i for i in D if i!=x and (x+i)%p not in R]
                    y=(high-x)%p
                    if it<5 and y in candidates:
                        f[x]=y
                    elif it<10 and (2*x)%p in candidates:
                        f[x]=2*x%p
                    else:
                        f[x]=rng.choice(candidates)
                why,seq=refute(p,T,R,f)
                count[why]+=1
        # Exact center pairing after White 1 and Black 2.
        T={0,1,2};R={0,p-2,p-3};E=set(range(p))-T-R
        f={x:(2-x)%p for x in E}
        why,seq=refute(p,T,R,f);count[why]+=1
    p=167; T={0,1,p-2};R={0,1,2};E=set(range(p))-T-R
    f={x:(-2*x if pow(x,(p-1)//2,p)==1 else -x*((p+1)//2))%p for x in E}
    why,seq=refute(p,T,R,f)
    assert why=="double"
    count[why]+=1
    for i in range(200):
        D=list(set(range(p))-T); rng.shuffle(D)
        f={x:D[j^1] for j,x in enumerate(D) if x in E}
        why,seq=refute(p,T,R,f)
        if why=="single":
            count[why]+=1;break
    else:raise AssertionError
    print(dict(count))
