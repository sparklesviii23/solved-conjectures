"""Three alternating sites: exact odd-width alpha port relation and universal interior links."""
from itertools import permutations
from collections import Counter

T='''
A 14 04635 12acb3 0:a 3:b 6:c
B 12 26035 3cccb12 0:c 4:a 7:b
C 12 26305 1c32 1:a 4:b
D 12 03625 12b3 0:a 1:bba 2:bcb 4:c
E 12 03526 12bb3 0:a 1:bba 3:bc
F 12 03526 1c2ab3 0:a 4:bc
G 12 30526 2babbc1ca3 0:b 5:aab
H 12 50632 2ba1cbc3 0:b 1:baabb
I 23 60451 2abbb3ac1 0:b 6:c 9:a
J 23 64051 321 1:bc 3:a 0:c 2:abcab
K 23 14605 21cbca3 2:b 7:c
L 23 16405 1ca32 5:b
M 01 23614 1b23 1:a 3:cbb 4:c
N 01 16342 1aa3b2 1:aabaa 2:ac 6:b
O 01 16234 1a3cb2 1:abaaa 6:b
P 01 16423 13abb2 1:baaaa 1:caa 3:c 6:b
Q 03 42516 12abc3 3:bcc 4:a
R 03 16425 13abc2 1:caa 1:baaaa 3:c 6:b
S 03 12645 1aa2ca3 1:aacaa 3:b 7:c
T 03 15624 12bac3 1:baaa 1:caaaa 6:c
U 03 15642 1aa2bacc3 1:aaba 1:aacaa 9:c
V 03 16254 1aaa32 1:aaaba 4:c 6:b
W 03 16542 1aa3b2 1:aabaa 1:aaca 4:cba 6:b
'''
def table():
    out={}
    for row in T.strip().splitlines():
        name,ports,s,path,*loops=row.split()
        p,q=map(int,ports)
        out[name]=p,q,tuple(map(int,s)),path,[(int(k.split(':')[0]),k.split(':')[1]) for k in loops]
    return out
TAB=table()
def adjacent(p,q,s):
    h,k,l,r,t=s
    assert sorted([p,r,t,6-q,h,k,l])==list(range(7))
    return {'1':(p,h,r),'2':(r,k,t),'3':(t,l,6-q),'a':(h,),'b':(k,),'c':(l,)}
def step(m,V):
    z=sum(1<<q for q in V)
    if z&m or not ((z|m)&1): return -1
    return (m|z)>>1
def trial(m,word,adj):
    for j in word:
        m=step(m,adj[j]);assert m>=0
    return m
def finite():
    count=0
    for name,(p,q,s,path,loops) in TAB.items():
        print(name,end=' ')
        assert sorted(j for j in path if j.isdigit())==list('123')
        adj=adjacent(p,q,s)
        assert trial(0,path,adj)==63
        for i,w in loops:
            assert 0<=i<=len(path) and set(w)<=set('abc')
            m=trial(0,path[:i],adj)
            assert trial(m,w,adj)==m
            count+=1
    print('rows',len(TAB),'loops',count)
def placement(name,*amount):
    p,q,s,path,loops=TAB[name]
    assert len(amount)==len(loops) and min(amount)>=0,(name,amount)
    for (j,w),v in reversed(sorted(zip(loops,amount))):
        path=path[:j]+w*v+path[j:]
    return p,q,s,path
def rules(p,q,a,b,c):
    if (p,q)==(1,4): return placement('A',a-1,b-1,c-1)
    if (p,q)==(1,2):
        if c>=3: return placement('B',c-3,a,b-1)
        if c==1: return placement('C',a,b)
        if b%2 and b<=2*a+5:
            z=(b-1)//2;j=min(z,a)
            return placement('D',a-j,j,z-j,2-z+j)
        if b==2: return placement('F',a-1,1)
        if not b%2 and b<=2*a+4:
            z=(b-4)//2
            return placement('E',a-z,z,2)
        if a%2==0: return placement('G',b-3-(a-2)//2,(a-2)//2)
        return placement('H',b-2-3*((a-1)//2),(a-1)//2)
    if (p,q)==(2,3):
        if a>=2 and b>=3: return placement('I',b-3,c-1,a-2)
        if c>=b: return placement('J',b,a,c-b,0)
        if a==1: return placement('K',b-1,c-2) if c>=2 else placement('L',b)
        assert b==2 and c==1
        return placement('J',0,a-2,0,1)
    assert a*b*c%2
    if (p,q)==(0,1):
        if b<=2*c+1: return placement('M',a,(b-1)//2,c-(b-1)//2)
        if c==1:
            if a%4==1: return placement('O',(a-1)//4,b-1-(a-1)//4)
            return placement('N',(a-3)//4,1,b-1-(a-3)//4)
        if a>4*b+2*c-7: return placement('N',b-1,c,0)
        z=min((a-1)//4,b-2);j=(a-1-4*z)//2
        return placement('P',z,j,c-j,b-2-z)
    if (p,q)==(0,3):
        if c==2*b-1: return placement('Q',(c-1)//2,a-1)
        if a<=2*c-1 or c>=3 and a<=4*b+2*c-5:
            i=min(b-1,(a-1)//4);j=(a-1)//2-2*i
            return placement('R',j,i,c-1-j,b-1-i)
        if c==1 and a%4==3: return placement('V',(a-3)//4,c,b-(a-3)//4)
        if 3*c<=a<=4*b+3*c-2 and a!=4*b+3*c-4:
            z=int((a-3*c)%4==0)
            i=(a-3*c-2+2*z)//4
            return placement('W',i,c-z,z,b-1-i-z)
        if b==1 and a%4==3: return placement('S',(a-3)//4,1,c-1-(a-3)//4)
        if (a-3*b+2)%4==0:
            j=(a-3*b+2)//4
            return placement('T',b-1,j,c-1-j)
        j=(a-3*b)//4
        return placement('U',b-1,j,c-2-j)
    raise ValueError((p,q))
def valid(p,q,a,b,c):
    """Exact for three odd widths. For general widths used only at interior opposite-parity ports."""
    assert 0<=p<=q and p+q<=6 and min(a,b,c)>0
    if not ((p+q)%2): return False
    if p: return True
    if q==1: return b<=2*c+1 or a<=max(4*b+c-2,4*b+2*c-7)
    if q==3: return c==2*b-1 or a<=max(4*c-1,3*b+4*c-6,4*b+3,4*b+3*c-2) and not (3<=c<=b and a==4*b+3*c-4)
    return False
def graph(s,q):
    V=adjacent(0,q,s)
    start=(0,0)
    goal=(63,63)
    forward={start:[]};rev={};todo=[start]
    for u in todo:
        m,f=u
        for j,w in enumerate('123abc'):
            if j<3 and f>>j&1:continue
            t=step(m,V[w])
            if t<0:continue
            v=t,f|1<<j
            forward[u].append((v,j))
            rev.setdefault(v,[]).append(u)
            if v not in forward:
                forward[v]=[];todo.append(v)
    if goal not in forward: return None
    keep={goal}
    todo=[goal]
    for v in todo:
        for u in rev.get(v,[]):
            if u not in keep:keep.add(u);todo.append(u)
    E=[(u,v,j) for u in keep for v,j in forward[u] if v in keep]
    return start,goal,keep,E
def potential(G,w):
    start,goal,keep,E=G
    P={start:0}
    for _ in keep:
        for u,v,j in E:
            if u in P:
                P[v]=max(P.get(v,-10**9),P[u]+(w[j-3] if j>=3 else 0))
    assert P.keys()==keep and P[start]==0
    assert all(P[v]>=P[u]+(w[j-3] if j>=3 else 0) for u,v,j in E)
    return P[goal]
def bounds():
    for q in [1,3]:
        count=Counter()
        for s in permutations(set(range(7))-{0,6-q}):
            G=graph(s,q)
            if G is None:continue
            h,k,l,r,t=s
            if h!=1:
                if q==1: assert potential(G,(0,1,-2))<=1
                else: assert potential(G,(0,-2,1))== -1 and potential(G,(0,2,-1))==1
                count['outside']+=1
            elif q==1:
                u,v,d=(2,4,-1) if k<=4 else ((4,1,-2) if l<=3 else (4,2,-7))
                assert potential(G,(1,-u,-v))<=d
                count[(u,v)]+=1
            else:
                u,v=k-2,l-2
                d=potential(G,(1,-u,-v))
                assert u<=4 and v<=4 and u+v<=7
                assert u+3*v+d<=11 and 3*u+v+d<=15
                assert 3*u+5*v+d<=25 and 3*u+7*v+d<=31
                if s==(1,6,5,4,2):
                    assert d<=-2
                else:
                    assert 3*u+3*v+d<=15
                count['affine']+=1
        print('extreme',q,dict(count))
def verify(a,b,c,p,q):
    P,Q,s,word=rules(p,q,a,b,c)
    assert (P,Q)==(p,q)
    assert Counter(word)==Counter('123'+'a'*a+'b'*b+'c'*c),(p,q,a,b,c,s,word)
    adj=adjacent(p,q,s)
    lengths=sorted(i+j+1 for i,w in enumerate(word) for j in adj[w])
    assert lengths==list(range(1,len(word)+7)),(p,q,a,b,c,s,word)
    return len(lengths)
def stress():
    cases=tot=0
    for p,q in [(1,2),(2,3),(1,4),(0,1),(0,3)]:
        for a in range(1,43 if not p else 16,1 if p else 2):
            for b in range(1,18,1 if p else 2):
                for c in range(1,18,1 if p else 2):
                    if valid(p,q,a,b,c):
                        cases+=1;tot+=verify(a,b,c,p,q)
    print('cases',cases,'edge checks',tot)
if __name__=='__main__':
    finite();bounds();stress()
