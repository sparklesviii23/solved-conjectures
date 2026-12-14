"""Independent audit strips of Younso et al. v1.6 Appendix F.
No check expands an enormous fixed-skeleton bound into actual labels.
"""
from functools import lru_cache
from random import Random

@lru_cache(None)
def order(b,e,odd=0):
    assert 0 <= e < b+odd and not (odd and b and 2*e==b)
    if not e: return tuple(i//2 for i in range(2*b+odd))
    if 2*e > b-1+odd:
        return tuple(b-1+odd*(i%2==0)-x
                     for i,x in enumerate(order(b,b-1+odd-e,odd)))
    if not odd and b==2*e+1:
        return (tuple(e-(i+1)//2 for i in range(2*e+1))
                +tuple(2*e-i//2 for i in range(2*e+1)))
    p=e+1+int(odd and b==3*e+1)
    return order(p,e)+tuple(x+p for x in order(b-p,e,odd))

def testorders():
    t=0
    for b in range(64):
        for odd in [0,1]:
            for e in range(b+odd):
                if odd and b and 2*e==b: continue
                z=order(b,e,odd)
                assert z[0]==e and z[-1]==b-1+odd-e
                assert sorted(z[::2])==list(range(b+odd))
                assert sorted(z[1::2])==list(range(b))
                assert sorted(x+y for x,y in zip(z,z[1:]))==list(range(2*b+odd-1))
                t+=1
    return t

def grow(seq,b,c,side):
    if seq[-1][0]!=side: seq=seq[::-1]
    assert seq[-1][0]==side
    e=b-1-seq[-1][1]
    return seq+[(side^1^(i%2),x+b) for i,x in enumerate(order(c,e))]

def op(x,y,H,t,A,entry):
    w=2*H
    delta=2 if entry is not None else 0
    B=H+x-delta//2+t
    C=(A+2*H+y+t)//2
    assert 1<=t<=y-x and 79*H<=100*A<=81*H and (A+y+t)%2==0
    s=(0,A,B,C,w)
    def step(seq,i,j):
        h=seq[-1][1]
        f=2*s[j]-1-h
        if i or not delta:
            return seq+[(1-u%2,k+s[i]) for u,k in enumerate(order(s[i+1]-s[i],f-s[i]))]
        e=A-3-f
        assert e>f+2 and f>2
        q=[(entry^(u%2),k) for u,k in enumerate([0,1,-1,-2,1,2,2,0])]
        q=grow(grow(q,3,f,1),3+f,e,0)
        if q[0][0]!=1: q=q[::-1]
        assert q[0]==(1,f) and q[-1]==(0,e)
        return seq+q
    v=[(0,w+x)]
    for i,j in ((3,4),(0,1),(2,2)): v=step(v,i,j)
    z=step([(0,w+y)],1,3)
    assert v[-1]==(0,H+y-delta//2) and z[-1]==(0,H+x-delta//2)
    v+=z[::-1]
    assert len(set(v))==len(v)
    assert set(v[1:-1])==({(r,k) for r in (0,1) for k in range(w)}
                         |({(entry,-1),(1-entry,-2)} if delta else set()))
    cross=[]; same=[]
    for (r,k),(a,b) in zip(v,v[1:]):
        if k<0 and b<0: continue
        if r!=a: cross.append(k+b)
        else: same.append(abs(k-b))
    assert sorted(cross)==list(range(-int(bool(delta)),2*w)) and same==[y-x]
    return len(cross)

def testop():
    cnt=edges=0
    for x,y in [(0,1),(3,7),(5,17),(3,27)]:
        H=100*(y+10)
        for t in sorted(set([1,y-x,(y-x+1)//2])):
            for low in (79*H//100,81*H//100-1):
                A=low+(low+y+t)%2
                for a in (None,0,1):
                    edges+=op(x,y,H,t,A,a)
                    cnt+=1
    return cnt,edges

def testlayers(D):
    p=D//5;a=(D-1)//2
    assert p%2 and 5*p==D
    F=0;holes=set();ends=[];units=[]
    def check():
        assert holes=={2*F-1-2*j for j in range(len(ends))}
        assert ends==[(F-r,F-(2*len(ends)+1-r)) for r in range(1,len(ends)+1)]
    def advance(m,jump,initial=False,reserve=False,optional=False):
        nonlocal ends,holes,F,units
        old=F
        oldends=[x for pair in ends for x in pair]
        dest={x+jump for x in oldends}
        if initial: dest|={F,F+m-1}
        if reserve: dest.add(F)
        assert len(dest)==2*len(ends)+2*initial+reserve and dest==set(range(F,F+m))
        new={2*x for x in dest}
        links={2*x+jump for x in oldends}
        if initial: links.add(2*F+m-1)
        if reserve: links.add(2*F+jump)
        assert len(links)==len(oldends)+initial+reserve
        if optional: links.add(2*F+jump-2)
        avail=holes|set(range(2*F,2*(F+m)))
        assert links<=avail and new<=avail and not (links&new)
        holes=avail-links-new
        ends=[(x+jump,y+jump) for x,y in ends]
        units=[r+2 for r in units]
        if initial: ends.insert(0,(F+m-1,F));units.insert(0,2)
        F+=m
        check()
    for b in range(1,a+1):
        advance(2*b,2*b-1,initial=True)
    assert units==list(range(2,2*a+1,2))
    assert F==a*(a+1)
    widths=[2+(i%4)*2 for i in range(a+1)]
    for j,w in enumerate(widths):
        l=D-2*j
        if j:
            x,y=ends.pop(0)
            u=units.pop(0)
            assert (x,y)==(F-1,F-1-l)
            assert u==4*j-2+2*sum(widths[:j])
            advance(l-1,l,optional=True)
        for _ in range(w): advance(l,l,reserve=True)
    assert not ends and not holes and F==2*a*a+sum((D-2*i)*w for i,w in enumerate(widths))
    return F

def testtrade():
    seqs=[[0,0,2,5,3,6,10,10],[1,5,13,11],[2,8,11,12],
          [3,1,4,7,7,6,9,13],[4,8,9,12,14,14]]
    terms=[];sums=[];diff=[]
    for i,q in enumerate(seqs):
        assert q[0]==i and q[-1]==i+10 and len(q)%2==0
        terms.extend(((i in [1,2,3])^(j%2),v) for j,v in enumerate(q))
        sums.extend(x+y for x,y in zip(q,q[1:]))
        diff.append(len(q)//2-3)
    assert len(set(terms))==len(terms)==30
    assert sorted(sums)==sorted(list(range(0,30,2))+list(range(5,24,2)))
    assert diff==[1,-1,-1,1,0]
    return len(sums)

def testbounds(s,R,k,n):
    D=((400*s*R)//10)*10+5
    a=(D-1)//2
    B=10000*(s+1)*D*2048**(2*s)
    U=(205*D)**a*4001**(a+1)*(B+D+10)
    C=2000*D*U
    L1=C*(n+1)
    T2=L1+(k-1)*((L1+R-1)//R)
    N=T2+n
    M=B*(n+1)-(B*(n+1)-N)%4
    M=4001**(a+1)*(M+D+10)-D-10
    W=(N-M)//2
    assert W%2==0 and M<=U*(n+1)
    P=0; widths=[0]*(a+1)
    for j in range(a,0,-1):
        l=D-2*j
        widths[j]=200*(P+M+D+10)+(2*D-2)*(j==a)
        P+=l-1+l*widths[j]
    assert P+M+D+10<=U*(n+1)
    dec=(2*a*a+sum((D-2*j)*w for j,w in enumerate(widths))-W)%(2*D)
    assert not dec%2
    widths[a]-=dec;P-=dec
    widths[0]=(W-2*a*a-sum((D-2*j)*w for j,w in enumerate(widths)))//D
    assert all(w>0 and w%2==0 for w in widths)
    assert W==2*a*a+sum((D-2*j)*w for j,w in enumerate(widths))
    assert widths[0]>=998*U*(n+1)
    assert 0<=T2-2*D*widths[0]<=4*U*(n+1)
    return D,C.bit_length()

if __name__=="__main__":
    print("orders",testorders(),"local",testop(),"transfer sums",testtrade())
    print("rung units",sum(testlayers(d) for d in range(5,156,10)))
    print("bounds",[testbounds(s,r,k,n) for s,r,k,n in [(1,1,1,0),(2,1,1,1),(3,2,2,33),(4,3,4,0)]])
