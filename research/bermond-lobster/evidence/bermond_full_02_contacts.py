"""Adjacent runs of stars: arbitrary odd-pair interfaces under local guards.
Python 3, no third-party packages. Run with assertions enabled.
The envelope table, pump and physical rank utilities are from 04_runs.py.
"""
from itertools import product, permutations
from functools import lru_cache
from random import Random
rows=[
['03425','','12b34',[[0,'a'],[1,'bba'],[3,'c']]],
['60437','25','2bb1cba34',[[0,'b'],[4,'aba'],[6,'c']]],
['03256','4','1baab2a34',[[0,'a'],[5,'bab'],[4,'c']]],
['50236','4','2bbcbacb1a34',[[0,'b'],[5,'c'],[10,'caa']]],
['02546','3','1ba2bcb34',[[0,'a'],[3,'b'],[7,'ccb']]],
['40657','23','2bbbb1cabc34',[[0,'b'],[10,'acabc'],[9,'a']]],
['04536','2','1cabaa2bac34',[[0,'a'],[9,'b']]],
['04635','2','12acb43c',[[0,'a'],[3,'b'],[6,'cb']]]]
def vec(w):return tuple(w.count(c) for c in 'abc')
def incid(i):
    s,e,w,L=rows[i]
    u,v,r,y,t=map(int,s)
    assert sorted([1,*map(int,s+e)])==list(range(6+len(e))) and w.count('3')==1 and w[-2]=='3' and ''.join(sorted(c for c in w if c.isdigit()))=='1234'
    return {'1':(1,u,y),'2':(y,v,t),'3':(t,r),'4':(t,*map(int,e)),'a':(u,),'b':(v,),'c':(r,)}
def mask(i):
    s,e,w,L=rows[i];T=incid(i)
    def adv(m,c):
        q=set(T[c])
        assert not (m&q) and 0 in m|q and len(q)==len(T[c])
        return {a-1 for a in m|q if a}
    M=[set()]
    for c in w:M.append(adv(M[-1],c))
    assert M[-1]==set(range(5+len(e)))
    for j,g in L:
        assert 0<=j<=len(w)-2 and g and set(g)<=set('abc')
        m=M[j]
        for c in g:m=adv(m,c)
        assert m==M[j]
def sub(x,y):return tuple(i-j for i,j in zip(x,y))
@lru_cache(None)
def combo(i,v):
    if min(v)<0:return None
    if max(v)==0:return ()
    for j,(_,g) in enumerate(rows[i][-1]):
        q=combo(i,sub(v,vec(g)))
        if q is not None:return (j,)+q
    return None
def classes():
    for b in product(range(1,6),repeat=3):
        for p in permutations(i for i,x in enumerate(b) if x>=4):
            v=list(b);last=None
            for i in p:
                while last is not None and (v[i],i)<last:v[i]+=2
                last=(v[i],i)
            yield tuple(v),tuple(tuple(2*int(j in p[i:]) for j in range(3)) for i in range(len(p)))
def hard(v,wide):
    a,b,c=v
    return b!=2 and not (wide==False and a%2==1 and b>=4 and a<=b<=c)
def covers(i,v,P,wide):
    s,e,w,L=rows[i]
    if wide and w[-1]!='4' or not wide and len(e)>1 or w[-1]!='4' and len(e)!=1:return
    q=combo(i,sub(v,vec(w)))
    d=[combo(i,t) for t in P]
    if q is not None and None not in d:return (i,q,d)
def choose(v,P,wide):
    for i in range(len(rows)):
        c=covers(i,v,P,wide)
        if c:return c
    raise AssertionError((v,P,wide))

templates={
 '1': ('EH',[1,1],[0],[0],[1],None),
 '2': ('EHH',[1,1,2],[0,2],[0,3],[1,4],None),
 '12': ('EHE',[1,0,0],[2],[1],[2],2),
 '22': ('EHHE',[1,0,3,1],[0,3],[2,2],[0,4],2),
 '21': ('EHHE',[1,1,2,2],[0,3],[0,3],[1,4],1),
 '111': ('EHEHE',[1,0,0,3,3],[2,4],[2,1],[1,4],1),
 '121': ('EHEHHE',[1,0,2,2,5,4],[0,4,5],[3,1,3],[0,4,6],1),
 '221': ('EHHEHHE',[1,0,4,3,3,6,6],[0,1,5,7],[2,2,5,4],[0,3,6,7],1)
}

# Row is a list of (spine rank, head rank or None, list of child ranks).
def axes(R):
    for i,(x,h,k) in enumerate(R):
        yield (i%2,x)
        if h!=None:yield (1-i%2,h)
        for y in k:yield (i%2,y)
def edges(R):
    for i,(x,h,k) in enumerate(R):
        if i:yield ((i%2,x),(1-i%2,R[i-1][0]))
        if h!=None:
            yield ((i%2,x),(1-i%2,h))
            for y in k:yield ((i%2,y),(1-i%2,h))
def ck(R):
    B=[[],[]]
    for a,x in axes(R):B[a].append(x)
    a,b=map(len,B)
    for w in B:assert sorted(w)==list(range(len(w)))
    assert sorted(x+y for (_,x),(_,y) in edges(R))==list(range(a+b-1))
    return R[0][0],len(B[(len(R)-1)%2])-1-R[-1][0]
def rev(R):
    V=[-1,-1]
    for a,x in axes(R):V[a]+=1
    return [(V[i%2]-x,None if h==None else V[1-i%2]-h,[V[i%2]-y for y in k]) for i,(x,h,k) in reversed(list(enumerate(R)))]
def base(key,widths):
    w,S,H,K,I,q=templates[key]
    hpos=[i for i in range(len(w)) if w[i]=='H']
    assert len(widths)==len(hpos)==len(H)==len(I)==len(K)
    R=[(s,None,[]) for s in S]
    for i,h,t in zip(hpos,H,K):R[i]=(S[i],h,[t])
    p,q0=ck(R)
    assert p==1 and (q is None or q0==q)
    E=[(i%2,t,h,n-1) for i,t,h,n in zip(hpos,I,H,widths)]
    for a,t,h,_ in E:
        assert a or p<t
        if q!=None and a==(len(w)-1)%2:assert t<=S[-1]
        for (z,x),(u,y) in edges(R):assert ((x if z==a else y)>=t)==(x+y>=t+h)
        assert 0<=t<=sum(b==a for b,x in axes(R))
    for i,(a,t,h,_) in enumerate(E):
        for b,u,g,_ in E[:i]:
            if a==b:assert t!=u and ((t<u)==(t+h<u+g))
            else:
                assert (h<u)!=(g<t)
                assert (h<u)==(t+h<u+g)
    up=lambda a,x:x+sum(k for b,u,g,k in E if a==b and u<=x)
    R=[(up(i%2,x),None if h is None else up(1-i%2,h),[up(i%2,y) for y in k]) for i,(x,h,k) in enumerate(R)]
    for i,(a,t,h,k) in zip(hpos,E):
        v=up(a,t)
        R[i][2].extend(range(v-k,v))
    p,q1=ck(R)
    assert p==1 and (q is None or q==q1)
    return R
def pump(R,c,d):
    assert R[0]==(1,None,[]) and len(R)>=2
    _,q=ck(R)
    up=[d+2,c+2]
    B=[R[0],(c-1,0,[j for j in range(c+2) if j not in (c-1,c)]),(d+3,c,list(range(2,d+2)))]
    B.extend((x+up[i%2],None if h==None else h+up[1-i%2],[y+up[i%2] for y in k]) for i,(x,h,k) in enumerate(R) if i)
    assert ck(B)==(1,q)
    return B
def env(A,B=None,q=1):
    # E A E or E A E B E; None exit means no trailing E
    z=2-len(A)%2
    if B is None:
        key=str(z)+('' if q is None else str(q));R=base(key,A[-z:])
    else:
        assert q==1
        y=2-len(B)%2
        key=str(z)+str(y)+'1'; X=A[-z:]+B[:y]
        R=rev(base('121',X[::-1])) if key=='211' else base(key,X)
        for j in range(y,len(B),2):R=rev(pump(rev(R),B[j+1],B[j]))
    for j in reversed(range(0,len(A)-z,2)):R=pump(R,A[j],A[j+1])
    assert ck(R)[0]==1 and (q is None or ck(R)[1]==q)
    return R
def H(X,p):
    assert p in [1,2]
    rows=[]
    i=0
    while i+1<len(X):
        c,d=X[i:i+2]
        P=[(p,d+1,[x for x in range(1,c+2) if x!=p]),(d+1-p,0,[x for x in range(d+1) if x!=d+1-p])]
        assert ck(P)==(p,p)
        rows.append(P);i+=2
    if i<len(X):
        c=X[i];assert p<=c
        rows.append([(p,0,[x for x in range(c+1) if x!=p])])
    return rows
def starter(X,p):
    if len(X)%2==0:return H(X,p)
    c=X[0]
    # true starter as an ordinary star, not an alpha row if c=1 and p=2
    return [([(p,0,[x for x in range(1,c+2) if x!=p])],'start')]+H(X[1:],p)
def check(X,rr):
    actual=[];labels=[];diffs=[];M=-1;e=None
    for R in rr:
        if isinstance(R,tuple):
            assert M==-1
            L=R[0]
        else:
            p,q=ck(R)
            n=sum(a==0 for a,x in axes(R))
            if M>=0:
                assert p in (e,M-e)
                if e==p:labels=[M-x for x in labels];e=M-e
                labels=[x+n for x in labels];e+=n
            D=[lambda x:n-1-x,lambda x:M+n+1+x]
            L=[(D[i%2](x),None if h is None else D[1-i%2](h),[D[i%2](y) for y in k]) for i,(x,h,k) in enumerate(R)]
        for x,h,k in L:
            actual.append(0 if h==None else len(k))
            if e!=None:diffs.append(abs(e-x))
            e=x; labels.append(x)
            if h!=None:
                labels.extend([h]+k);diffs.extend([abs(x-h)]+[abs(h-y) for y in k])
        M=len(labels)-1
        if not isinstance(R,tuple):assert q in (e,M-e)
    assert actual==sum((a+[0] for a in X),[])[:-1]
    assert sorted(diffs)==list(range(1,M+1)) and sorted(labels)==list(range(M+1))
    return M

def a3(v,z):
    p=sorted((i for i,x in enumerate(v) if x>=4),key=lambda i:(v[i],i))
    b=[min(x,4+(x%2)) for x in v];last=None;K=[];P=[]
    for j,i in enumerate(p):
        while last is not None and (b[i],i)<last:b[i]+=2
        last=(b[i],i)
        K.append((v[i]-b[i])//2-sum(K))
        assert K[-1]>=0
        P.append(tuple(2*int(h in p[j:]) for h in range(3)))
    i,Q,D=choose(tuple(b),P,z>=2)
    J=Q+sum((k*d for k,d in zip(K,D)),())
    X=expand(i,J,z)
    assert [len(x[2]) for x in X]==[0,v[0],0,v[1],z,v[2]]
    return X

def expand(i,J,z):
    s,e,w,L=rows[i]
    W=['']*(len(w)+1)
    for j in J:
        k,g=L[j];W[k]+=g
    w=''.join(x+c for x,c in zip(W,w+' '))[:-1]
    h,f,g,y,t=map(int,s)
    leaf=lambda x:[i for i,c in enumerate(w) if x==c]
    G=list(map(int,e))+list(range(6+len(e),6+z))
    X=[(1,None,[]),(w.index('1'),h,leaf('a')),(y,None,[]),
       (w.index('2'),f,leaf('b')),(t,w.index('4'),G),(w.index('3'),g,leaf('c'))]
    assert ck(X)==(1,1)
    return X

def simple(a,b):
    # E H_a E H_b, odd b.
    k=(b-1)//2;x=a-k;M=a+b+1
    assert x>=0 and b==2*k+1
    A=list(range(x))+list(range(x+3,M,3))
    assert len(A)==a
    X=[(1,None,[]),(x,0,A),(2,None,[]),(M-1,3,[i for i in range(M+1) if i not in A and i not in (x,M-1)])]
    assert ck(X)==(1,1)
    return X

def link(X,Y):
    assert len(X)%2 and len(Y)%2
    a,b=X[-1],Y[0];post=[]
    if b==2:
        R=[(1,None,[]),(a,0,list(range(a))),(2,None,[])]
        assert ck(R)==(1,0)
        post=[[(0,0,[1,2])]]+H(Y[1:],2)
    elif b%2 and b<=2*a+1:
        R=simple(a,b);post=H(Y[1:],1)
    else:
        R=a3((a,b,Y[2]),Y[1]);post=H(Y[3:],1)
    for j in reversed(range(0,len(X)-1,2)):R=pump(R,X[j],X[j+1])
    return [R]+post
def flip(R):return [rev(r) for r in reversed(R)]


def can(X,Y):
    # Directed buffered contact: E,X,E,Y accepts 1 -> 1 or 2.
    if len(X)%2==0 or len(Y)%2==0:return False
    a,b=X[-1],Y[0]
    if b==2 or b%2==1 and b<=2*a+1:return True
    return len(Y)>=3 and hard((a,b,Y[2]),Y[1]>=2)
def through(X,p):
    if not len(X)%2:return H(X,p)
    j=next(i for i in range(0,len(X),2) if X[i]==p+p)
    return H(X[:j+1],p)+H(X[j+1:],p)
def straight(X,p):
    return not len(X)%2 or 2*p in X[::2]
def allowed(X):
    for j in range(2,len(X)-1): # target j+1, runs numbered from one
        U,V=X[j-1],X[j]
        if len(U)%2 and len(V)%2:
            if not (straight(V,1) or can(U,V)):return False
            if j>=3 and not (straight(U,2) or can(V[::-1],U[::-1])):return False
    return True
def construct(X):
    assert X and allowed(X)
    if len(X)==1:return starter(X[0],1)
    # At cuts after R_i or R_i E keep paths to feasible exit ports.
    # Linked lists avoid copying a complete prior realization on each step.
    def put(D,q,T,P=None):
        if q not in D:D[q]=(P,T)
    A=[{p:(None,starter(X[0],p)) for p in (1,2)}]
    B=[{1:(None,[rev(env(X[0][::-1],q=None))])}]
    for j in range(1,len(X)-1):
        V=X[j];U=X[j-1];Y={};Z={}
        for p in (1,2):
            if p in B[-1] and straight(V,p):put(Y,p,through(V,p),B[-1][p])
        if j>=2 and 1 in A[-2] and can(U,V):
            put(Y,1+(V[0]==2),link(U,V),A[-2][1])
        if 1 in A[-1]:
            put(Z,2,[env(V,q=2)],A[-1][1])
            if not len(V)%2:put(Z,1,[env(V,q=1)],A[-1][1])
        if 2 in A[-1]:put(Z,1,[rev(env(V[::-1],q=2))],A[-1][2])
        if j>=2:
            if 1 in A[-2]:put(Z,1,[env(U,V)],A[-2][1])
            p=1+(U[-1]==2)
            if p in B[-2] and can(V[::-1],U[::-1]):
                put(Z,1,flip(link(V[::-1],U[::-1])),B[-2][p])
        assert 1 in Z and (1 in Y or 1 in A[-1] and 2 in Z and len(V)%2)
        A.append(Y);B.append(Z)
    C=B[-1][1];L=[]
    while C is not None:
        C,T=C;L.append(T)
    return [z for T in reversed(L) for z in T]+H(X[-1],1)

def test():
    for key,(w,*_) in templates.items():base(key,[1]*w.count('H'))
    for i in range(len(rows)):mask(i)
    C=list(classes());assert len(C)==201
    n=0
    for v,P in C:
        for wide in (False,True):
            if hard(v,wide):
                choose(v,P,wide);n+=1
    print('proved: old cuts',len(templates),'rows',len(rows),'loops',sum(len(row[-1]) for row in rows),'cones',len(C),'required',n)
    rng=Random(71);q=0;edges=0
    for v,P in C:
        for z in (1,2,31):
            if not hard(v,z>=2):continue
            u=list(v)
            for p in P:
                t=rng.randrange(1,31)
                u=[i+t*j for i,j in zip(u,p)]
            R=a3(tuple(u),z)
            q+=1;edges+=check([[],[u[0]],[u[1],z,u[2]]],[R])
    for a in range(1,32):
        for b in range(1,2*a+2,2):
            q+=1;edges+=check([[],[a],[b]],[simple(a,b)])
    print('contact regressions',q,'edge differences',edges)
    m=e=0
    def trial(c):
        if c=='V':return [rng.randint(1,20) for _ in range(2*rng.randint(1,4))]
        if c in 'ad' and rng.randrange(2):return [2 if c=='d' else rng.choice([1,3])]
        X=[rng.randint(2,11) for _ in range(2*rng.randint(1,4)+1)]
        X[0]=2 if c in 'cd' else rng.choice([1,3,7,16,19])
        X[-1]=2 if c in 'bd' else rng.choice([1,3,7,16,19])
        return X
    for j in range(1,6):
        for w in product('abcdV',repeat=j):
            X=[trial(c) for c in w]
            X[0]=[rng.randint(1,18) for _ in X[0]]
            X[-1]=[rng.randint(1,18) for _ in X[-1]]
            e+=check(X,construct(X));m+=1
    for j in range(200):
        X=[]
        for _ in range(5+j%41):
            U=[rng.randint(1,30) for _ in range(5)]
            if rng.randrange(2):U[1]=U[-2]=1;U[0]=2;U[-1]=4
            else:U[1]=U[-2]=2
            X.append(U)
        e+=check(X,construct(X));m+=1
    print('whole words',m,'edge differences',e)
if __name__=='__main__':test()
