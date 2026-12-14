"""Replay both designated-sign assertions. Signed coordinates. No packages."""
def step(p,q,T,V,d):
    d%=p
    y=(q-d)%p
    assert d not in T and y not in V, (p,q,T,V,d,y)
    return y,T|{d},V|{y}

def moves(p,q,T,V):
    return (d for d in range(1,p) if d not in T and (q-d)%p not in V)

def force(p,r):
    # target {-1,+1}; use sign orientation in proof
    if r==1 or r==p-1: r=p-1
    elif r==2 or (2*r)%p==1:r=p-r
    assert r not in (2,(p+1)//2)
    q,T,V=step(p,0,{0},{0},r)
    q,T,V=step(p,q,T,V,-((p+1)//2) if r==p-1 else -1)
    count=[0,0,0]
    for d in moves(p,q,T,V):
        z,A,B=step(p,q,T,V,d)
        if 1 in A:count[0]+=1;continue
        if (z-1)%p not in B:
            step(p,z,A,B,1)
            count[1]+=1;continue
        assert r!=p-1 and d==p-r
        w,C,E=step(p,z,A,B,r-1)
        assert w==(2-r)%p
        ww=list(moves(p,w,C,E))
        assert p==7 or ww
        for e in ww:
            y,J,L=step(p,w,C,E,e)
            assert 1 not in J
            step(p,y,J,L,1)
            count[2]+=1
    return count
if __name__=='__main__':
    for p in range(7,302,2):
        if any(p%d==0 for d in range(2,p)):continue
        totals=[sum(v) for v in zip(*(force(p,r) for r in range(1,p)))]
        print(p,totals)
