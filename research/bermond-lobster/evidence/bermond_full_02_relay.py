"""Arithmetic replay for 02_relay.md. Save 02_macro.py as macro.py.
No tests here assume a numerical threshold for 02_centered."""
from macro import Set,Counter,rng,stats,partition,pressure,lin,trades,runhead,choose,close,gap

def opened(a,q,kind,f,A,I):
    m,Q=gap(q)
    d=2*A-1
    A=(d+1)//2;g=40*a+2*rng.randrange(17);h=4*d+g
    H=Counter({0:f+a})
    if kind==0:H[a-1]=h-H[0]
    elif kind==1:H[1]=(h-H[0])//2;H[a-1]+=h-sum(H.values())
    elif kind==2:H[a-1]=h//2-1;H[0]=h-H[a-1]
    else:
        for j in range(1,a):H[j]=(h-f-a)//(a-1)
        H[1]+=h-sum(H.values())
    u=max(k for k in H if H[k])
    ell=(h-q+m)//2;t=(h-q-m)//2;B=A+ell-a;J=A+t-a;V=B+J-1
    s=t-d;L=B+d
    D0,_,_=runhead(H.copy(),L,6*d//5)
    e=sum(2*j<9*d for j in D0.holes)
    n4=2*d+1+m-u+q+e;n7=h-n4
    D,seq,C=runhead(H,L,n4)
    E,_,P=runhead(H,L+n4+s,n7)
    assert not sum(H.values()) and sum(2*j<9*d for j in D.holes)==e
    E4=D.holes.copy();E7=E.holes.copy()
    u=len(E4);w=len(E7);P+=C
    b=d+m-u;c=s-a
    M=L+n4+s
    promoted=[(y+z,y,z)for y,z in zip(range(f,f+a),sorted(E7|set(range(M-a,M-w))))]
    assert len(promoted)==a and len({x for x,_,_ in promoted})==a
    assert min(x for x,_,_ in promoted)>=M and max(x for x,_,_ in promoted)<M+n7
    cut=M+c+u-e
    for x,y,z in promoted:
        if x<cut:cut+=1
    widths=[c+e,d+m-e,d,d+1,b+q+e,s,cut-M,n7-cut+M]
    k=A;L0=[]
    for r in widths:L0.append(Set(k,k+r));k+=r
    assert k==A+2*h-q-a
    t1,t2,t3,h4,h5,t6,h7,h8=L0
    Z=[Set(A,A+d-a),Set(A+d-a,J),Set(J,L-u),Set(L+n4,L+n4+s-a)]
    z1,z2,z3,z6=Z
    X=[V+r for r in Q]
    for x in X:h5.drop(x)
    exc=promoted.copy()
    for x,y,z in promoted:(h7 if x<cut else h8).drop(x)
    for i in range(a):
        z=sorted(I,reverse=True)[i]
        x=L+i;y=x-z
        h4.drop(x);t3.drop(y);exc.append((x,y,z))
    for j in sorted(E4):
        exc.append(choose(*((h5,t1) if 2*j<9*d else (h7,t2)),j))

    heads=h4.s+h5.s+h7.s+h8.s+sum(X)+sum(x for x,y,z in exc)
    base=3*heads-2*(lin(A,k)+lin(f,f+a))-sum(X)
    assert 2*base==d*(g-6*e+6*u-6)+g*g-3*g*(m+q+e-u+1)+3*(m+q)**2+3*(m+q)*(e-u+1)+q+2*a*(5*d+g+1-2*f-2*a)
    base+=lin(f,f+a)-sum(I)
    z=2*d+((base-P+4*d)%3)
    z2.drop(z);exc.append(choose(h4,t6,z,-1))
    rows=[(h4,t3,z1),(h5,t2,z3),(h7,t1,z6),(h8,t6,z2)]
    M=sum(map(pressure,rows))
    assert M==base-P+2*z and M>0 and not M%3
    def label(x):return next(j for last,j in seq if x<last)
    def allow(y,x):
        j=label(x)
        return y-j in z3 and y-j not in D
    for y,x in trades(t3,h4,M//3,d,allow):
        j=label(x);z3.drop(y-j);z3.add(x-j);D.drop(x-j);D.add(y-j)
    cycle=[((1,0),(h4,h5)),((0,3),(z1,z2)),((3,2),(h7,h8)),((2,1),(t1,t2))]
    close(rows,cycle,[(4,3,1),(5,2,3),(7,1,6),(8,6,2)],d)
    partition(f,k,L0+[Set(f+a,A)],X+[v for x,y,z in exc for v in (x,y)])
    old=Set(f,A)
    for z in I:old.drop(z)
    partition(f,k,Z+[D,E,old],[z for x,y,z in exc])
    assert all(x.ends()[0]>=B for x in (h4,h5,h7,h8,t3,t6))
    assert all(x.ends()[1]<B for x in (t1,t2))
    assert all(x.ends()[1]<J for x in (z1,z2))
    assert all(x.ends()[0]>=J for x in (z3,z6,D,E))
    for x,y,z in exc:assert x>=B and abs(x-y)==z and (y<B)==(z>=J)
    stats['macro']+=1
    stats['explicit holes']+=u+w


def inner(a,kind,f,A,I):
    m,Q,q=0,[],0
    d=2*A-1
    A=(d+1)//2;g=40*a+2*rng.randrange(17);h=4*d+g
    H=Counter({0:0})
    if kind==0:H[a-1]=h-H[0]
    elif kind==1:H[1]=(h-H[0])//2;H[a-1]+=h-sum(H.values())
    elif kind==2:H[a-1]=h//2-1;H[0]=h-H[a-1]
    else:
        for j in range(1,a):H[j]=h//(a-1)
        H[1]+=h-sum(H.values())
    u=max(k for k in H if H[k])
    ell=(h-q+m)//2;t=(h-q-m)//2;B=A+ell-a;J=A+t;V=B+J-1
    s=t-d;L=B+d
    D0,_,_=runhead(H.copy(),L,6*d//5)
    e=sum(2*j<9*d for j in D0.holes)
    n4=2*d+1+m-u+q+e-a;n7=h-n4
    D,seq,C=runhead(H,L,n4)
    E,_,P=runhead(H,L+n4+s+a,n7)
    assert not sum(H.values()) and sum(2*j<9*d for j in D.holes)==e
    E4=D.holes.copy();E7=E.holes.copy()
    u=len(E4);w=len(E7);P+=C
    b=d-u-a;c=s
    M=L+n4+s+a
    O=E7|set(range(M-a,M-w))
    assert len(O)==a and min(O)>=a
    widths=[s+e,d-a-e,d,d+1,b+e,s+a,s+u-e,s+a-1]
    k=A;L0=[]
    for r in widths:L0.append(Set(k,k+r));k+=r
    assert k==A+2*h
    t1,t2,t3,h4,h5,t6,h7,h8=L0
    Z=[Set(A,A+d-a),Set(A+d-a,J),Set(J,L-u),Set(L+n4,L+n4+s)]
    z1,z2,z3,z6=Z
    X=[V+r for r in Q]
    for x in X:h5.drop(x)
    exc=[]
    for i in range(a):
        z=sorted(I,reverse=True)[i]
        x=L+i;y=x-z
        h4.drop(x);t3.drop(y);exc.append((x,y,z))
    for j in sorted(E4):
        exc.append(choose(*((h5,t1) if 2*j<9*d else (h7,t2)),j))

    heads=h4.s+h5.s+h7.s+h8.s+sum(X)+sum(x for x,y,z in exc)
    base=3*heads-2*lin(A,k)+sum(O)-sum(I)
    assert 2*base==d*(g-6*e+6*u-6)+g*g-3*g*(m+q+e-u+1)+3*(m+q)**2+3*(m+q)*(e-u+1)+q+6*a*(-h+s+n7)+2*sum(O)-2*sum(I)
    z=2*d+((base-P+4*d)%3)
    z2.drop(z);exc.append(choose(h4,t6,z,-1))
    rows=[(h4,t3,z1),(h5,t2,z3),(h7,t1,z6),(h8,t6,z2)]
    M=sum(map(pressure,rows))
    assert M==base-P+2*z and M>0 and not M%3
    def label(x):return next(j for last,j in seq if x<last)
    def allow(y,x):
        j=label(x)
        return y-j in z3 and y-j not in D
    for y,x in trades(t3,h4,M//3,d,allow):
        j=label(x);z3.drop(y-j);z3.add(x-j);D.drop(x-j);D.add(y-j)
    cycle=[((1,0),(h4,h5)),((0,3),(z1,z2)),((3,2),(h7,h8)),((2,1),(t1,t2))]
    close(rows,cycle,[(4,3,1),(5,2,3),(7,1,6),(8,6,2)],d)
    partition(A,k,L0,X+[v for x,y,z in exc for v in (x,y)])
    old=Set(f,A)
    for z in I:old.drop(z)
    partition(f,k,Z+[D,E,old],[z for x,y,z in exc]+list(O))
    assert all(x.ends()[0]>=B for x in (h4,h5,h7,h8,t3,t6))
    assert all(x.ends()[1]<B for x in (t1,t2))
    assert all(x.ends()[1]<J for x in (z1,z2))
    assert all(x.ends()[0]>=J for x in (z3,z6,D,E))
    for x,y,z in exc:assert x>=B and abs(x-y)==z and (y<B)==(z>=J)
    stats['inner']+=1
    stats['explicit holes']+=u+w


    return k,O

def descend(a,f,M):
    lim=10**8*a
    depth=0
    while M>lim:
        v=(M-8*(f+a)+4-40*a)//17
        v-=(M-v)%2
        assert M<=18*v and 17*v<M and 40*a<=M-v-4*(2*(f+a+2*v)-1)<40*a+34
        M=v;depth+=1
    assert lim<=18*M and M>=2*(f+a)-1
    stats["descents"]+=1
    stats["depth"]=max(stats["depth"],depth)

if __name__=="__main__":
    for n in (3,4):
        for x in (0,1,3,5):
            a=n;f=4*n+1
            A=f+a+2*10**14;Z=set(range(f,f+a))
            for j in range(x):A,Z=inner(a,(x+j)%4,f,A,Z)
            opened(a,6*(x%2),x%4,f,A,Z)
    for ty in range(1,300):
        for t in (12,24,480):
            descend(ty,15*ty,rng.randrange(10**t,10**(t+1)))
    print(dict(stats))
