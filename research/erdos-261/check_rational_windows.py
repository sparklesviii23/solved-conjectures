"""Cross-check rational_windows.md against direct branching, with small integer data."""
from math import log2
from check_multicarries import D, direct


def test(m,u,H,L,n):
    N=1<<m
    s=H-n
    t=(L+1)*m-s-1
    assert 0<=t<m
    c=u*H-N
    B=abs(c)+u*((L+2)*m+4)
    if 4*u*(3*B)**(L+1)>=N:return None
    C=u*(n+(L+1)*m-1)-N
    # Candidate t and endpoint determined from the start alone.
    a=[u]
    for i in range(L,0,-1):
        a.append((u*i*m-C)*a[-1]+u*D(a[-1]))
        if not 0<a[-1]<N:return 0
    a.reverse()
    if (a[0]&-a[0])!=1<<t:return 0
    if u*(D(a[0]-1)-2)!=C*a[0]:return 0
    assert u*D(a[0])-C*a[0]==u<<(t+1)
    x=sum(A<<(m*i) for i,A in enumerate(a))
    q=(1<<s)-(x>>t)
    assert 0<q<1<<s and q%2 and H*q-D(q)==n<<s
    # The scalar inequalities are diagnostics, not used to accept a word.
    U=m-log2(u)
    Z=S=0.0
    delta=log2(a[0])-C/u
    for i in range(1,L+1):
        r=i*U-Z
        for _ in range(25):r=i*U-Z-log2(r)
        Z+=log2(r)
        R=a[i-1]/(u*a[i])
        S+=log2(R)
        assert delta-2-1e-10<S-Z<delta+1e-10
    assert abs((N-u*n)/u-((L+1)*U-Z))<1+1e-9
    return q


if __name__=="__main__":
    total=hits=0
    groups={}
    # Include m=923 for the exact paired example at u=9.
    for m in (32,48,64,96,128,160,256,923):
        N=1<<m
        for u in ((9,) if m>256 else (1,3,5,7,9,13,17,25,31)):
            for L in ((1,) if m>256 else (1,2,3)):
                for H in range(N//u-4,N//u+9):
                    if H%2:continue
                    for t in (range(10,17) if m>256 else range(m)):
                        s=(L+1)*m-t-1
                        n=H-s
                        q=test(m,u,H,L,n)
                        if q is None:continue
                        cnt,dq=direct(n,H)
                        assert cnt==int(bool(q)) and dq==q
                        if cnt:
                            assert (m,u,L) not in groups
                            groups[m,u,L]=n,H
                            hits+=1
                        total+=1
    assert (923,9,1) in groups
    assert groups[923,9,1][1]-groups[923,9,1][0]==1832
    for i in range(1,5001):
        assert log2(i)-D(i)/i<=2-2/i+1e-13
        assert D(i)-D(i-1)==2*(i&-i)-2
        for j in (1,7,31,i//2+1):
            assert D(i+j)>=D(i)+D(j)
    print("PASS",total,"direct rational-window comparisons,",hits,"exact words,",
          "including the two-block example at u=9")
