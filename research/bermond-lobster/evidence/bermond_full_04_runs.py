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
from itertools import product
from random import Random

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
    c=X[0];z=[x for x in range(c+1) if x!=c-p]
    # true starter as an ordinary star, not an alpha row if c=1 and p=2
    return [([(p,0,[x for x in range(1,c+2) if x!=p])],'start')]+H(X[1:],p)
def route(X):
    n=len(X)
    if n==1:return starter(X[0],1)
    # Q: after the most recent run; P: after that run plus following E
    Q={p:starter(X[0],p) for p in (1,2)}
    P={1:[rev(env(X[0][::-1],q=None))]}
    G=None
    for i in range(1,n-1):
        ev=len(X[i])%2==0
        U={k:v+H(X[i],k) for k,v in P.items()} if ev else {}
        V={}
        if 1 in Q:
            V[2]=Q[1]+[env(X[i],q=2)]
            if ev:V[1]=Q[1]+[env(X[i],q=1)]
        if 2 in Q:V[1]=Q[2]+[rev(env(X[i][::-1],q=2))]
        if G is not None:V[1]=G+[env(X[i-1],X[i])]
        G=Q.get(1);Q=U;P=V
    if 1 in P:return P[1]+H(X[-1],1)
    if 1 in Q:return Q[1]+[env(X[-1],q=None)]
    if 2 in P and len(X[-1])%2==0:return P[2]+H(X[-1],2)
    return None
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
def rules(t):
    if len(t)==1:return True
    q,p,g=3,1,0
    for v in t[1:-1]:
        q,p,g=(0 if v else p),g|((2 if v else 3) if q&1 else 0)|(q>>1),q&1
    return bool((1 in (p&1,q&1)) or (not t[-1] and p&2))
def covered(t):
    def spaced(u):
        for v in ''.join(map(str,u)).split('000'):
            if sum(v[i:i+2]=='11' for i in range(len(v)-1))>1:return False
        return True
    return not ('11' in ''.join(map(str,t[1:-1]))) or spaced(t[1:]) or spaced(t[-2::-1])
def test():
    for key,(w,S,Hd,K,I,q) in templates.items():
        for sizes in product([1,2,9],repeat=len(Hd)):base(key,list(sizes))
    g=Random(74)
    count=total=covered_n=0
    for k in range(1,14):
        for t in product((0,1),repeat=k):
            direct=rules(t)
            if covered(t):assert direct or rules(t[::-1]);covered_n+=1
            if not direct and not rules(t[::-1]): continue
            X=[[g.randint(1,10) for i in range(g.randrange(1,4)*2-b)] for b in t]
            if not direct:X=X[::-1]
            rr=route(X)
            assert rr is not None
            total+=check(X,rr);count+=1
    print('words',count,'family',covered_n,'edges',total)
if __name__=='__main__':test()
