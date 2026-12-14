"""Replay the lag certificate. No external libraries."""
def families():
    boards=states=edges=traces=corrections=0
    for m in range(1,100):
        for n in range(m+2,2*m+3):
            p=2*n+1
            A=[i//2 if i%2==0 else m-i//2 for i in range(m+1)]
            prefix=A+[x+m+1 for x in reversed(A)]
            assert set(prefix)==set(range(2*m+2))
            T={(b-a)%p for a,b in zip(prefix,prefix[1:])}
            assert T==set(range(1,m+2))|set(range(p-m,p))
            for d in range(m+2,n+1):
                V=set(prefix)|{m+1+d}
                D=set(range(1,p))-T-{d}
                Y=set(range(p))-V
                U={(y-d)%p for y in Y}
                X=set(range(m+2,n+1))-{d}
                if d==2*m+2:
                    assert n==2*m+2
                    c=(m+1+d)%p
                    assert {e for e in D if (c+e)%p in Y}=={p-m-1}
                    e=p-m-1
                    z=(c+e)%p
                    b=m+2
                    assert b in D-{e}
                    x=(z+b)%p
                    assert x in Y-{z}
                    assert not any((x+v)%p in Y-{z,x} for v in D-{e,b})
                    corrections+=1
                    continue
                assert D==X|{p-v for v in range(m+1,n+1)}
                assert U==set(range(2*m+2-d,p-d))-{m+1}
                assert not (X-U)
                K=min(n,p-m-2-d)
                assert {e for e in D if (m+1+e)%p in U}=={e for e in X if e<=K}
                boards+=1
                # For small sizes directly recurse from rules.
                if m<=10:
                    def check(D,Y,x,e0):
                        nonlocal states,edges
                        states+=1
                        for e in D:
                            y=(x+e)%p
                            if y not in Y:continue
                            assert e in X and (p-e0) in D-{e}
                            z=(y-e0)%p
                            assert z in Y-{y}
                            edges+=1
                            check(D-{e,p-e0},Y-{y,z},z,e)
                    check(D,Y,m+1+d,m+1)
                # Every increasing subsequence up to floor((p-1-d)/2) is valid.
                S=sorted(x for x in X if 2*x<=p-1-d)
                es=[m+1]+S
                assert all(b+a in U for a,b in zip(es,es[1:]))
                assert len({a+b for a,b in zip(es,es[1:])})==len(S)
                traces+=len(S)
    print("families",boards,states,edges,traces,corrections)


if __name__=='__main__':families()
