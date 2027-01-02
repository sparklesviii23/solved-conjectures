def test(n,L):
    K=(1<<(L//2))//16
    if K<max(n,L):return
    r={n:n}
    b={}
    for i in range(n+1,n+K+L):
        b[i]=int(2*r[i-1]>=i)
        r[i]=2*r[i-1]-i*b[i]
        if r[i]==0:return
    W={}
    for a in range(n,n+K):
        w=sum(b[a+i]<<(L-i) for i in range(1,L+1))
        W.setdefault(w,[]).append(a)
    A={}
    from fractions import Fraction
    for v in W.values():
        if len(v)<2:continue
        for a in v:
            c=v[0] if a!=v[0] else v[1]
            A[a]=Fraction(r[a]-r[c],a-c)
            assert 0<A[a]<1
            assert A[a]==A[v[0]]
    for a in A:
        if a+1 in A:
            assert A[a+1]==2*A[a]-b[a+1]
    P=len(W)
    assert K<=P+(P+1)*P
    return K,P
for n in [2,3,7,10,31,56,102,258,278,669,1782,1934,2229,2387,3817,5325,88225]:
 for L in range(18,46,2):
    t=test(n,L)
    if t:print(n,L,t)
