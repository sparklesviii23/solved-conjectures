"""Two-ended arithmetic check of 02_chambers. Python 3.10+ with assertions.
No F assignment generation: the independent 04_mortar checker handles that.
Always verifies exact arithmetic in compressed AP coordinates. Run --dense for
a contiguous slot-by-slot profile on the seed edge 0--1 (several hundred MB).
"""
import sys
from random import Random

def align(k,L,Y,B):
    assert k%512==0 and k>=512 and L>=100*k*k
    m,u=divmod(L-3968,k-8)
    Z=Y+B+m*k
    out=[]; W=set()
    for j in range(k-8):
        h,t=divmod(j,128)
        s=128*h+(119-t)%128
        assert s<k-8 and s not in W
        W.add(s)
        a=4*(t+128*(j>=k//2))-510
        n=m+s-j-a+(j>=k-8-u)
        y=Y+j*(k-1); z=y+n*k
        w=Z+s*(k+1); v=w-n*k
        d=v-y
        assert n>0 and d==w-z==B+j+s+k*(a-(j>=k-8-u))
        assert Y<=y<z<w and y<v<w and abs(d-B)<=512*k
        assert z<=Y+m*k+(k-1)**2+638*k
        assert v>=Y+B-512*k and z<Z-100 and v>Y+(k-1)**2+100
        # High head at y+t*k pays difference y+(t-1)*k.
        # Low head at v+(t-1)*k pays crossing sum v+t*k.
        assert (y+k)-k==y and z-k==y+(n-1)*k and w-d==z
        assert v+k==w-(n-1)*k and (w-k)+k==w and y+d==v
        out.append((y,z,v,w,d,n))
    assert sum(a[-1] for a in out)==L
    high={y%k:y for y,z,v,w,d,n in out}
    low={w%k:w for y,z,v,w,d,n in out}
    assert len(high)==len(low)==k-8
    for y,z,v,w,d,n in out:
        for t in range(1,9):
            assert high.get((y-t)%k,y)>y-t
            assert low.get((w-t)%k,-1)<w-t
    j0=Y+k*k+1
    assert j0+4*k<Y+m*k-650*k
    mids={y%k for y,z,v,w,d,n in out if y+k<=j0 and z>j0+2*k}
    assert len(mids)==k-8 and any((x+1)%k in mids for x in mids)
    return out

def lay(f,P,data,r,op=0):
    # data tuple (k, half group size, odd flag, theta)
    # P is default P width parity. Initial seed a star at 0.
    ks=[k for k,L,o,t in data]; K=sum(k-8 for k in ks)
    Q=sum(L for k,L,o,t in data); km=max([512]+ks)
    assert len(ks)==len(set(ks)) and all(k<512*f for k in ks)
    E=73+10*km**2
    Y=4096*(f+1)+E+8192*sum(ks)+1024*K+1
    a,b=512*f+128,512*f+256+op
    old=set(range(0,f*512,512))
    if P: old.update((a,b,a+b))
    assert all(j%128 in (0,1)for j in old)
    prev=sorted(old)
    assert all(v-u>=128 for u,v in zip(prev,prev[1:]))
    Ds=[]; rows=[]; nlow=nhigh=phi=0
    for k,L,o,t in data:
        B=E+4096*k+t; E+=8192*k
        A=align(k,L,Y,B)
        for y,z,v,w,d,n in A:
            assert d%128==64+t and (d-r)%128 in (63,64,65)
            assert d>10
            Ds.append(d)
            nhigh+=o*n; nlow+=o*n
            phi+=o*(n*(y+v-r)+n*n*k)
            assert (n*(y+v-r)+n*n*k-n*(B+1-r))%2==0
            rows.append((k,o,y,z,v,w,d,n))
        Y2=max(w for y,z,v,w,d,n in A)+200+1-t
        assert Y2-Y<=L+8*L//(k-8)+B+2*k*k+220
        Y=Y2
    allfront=sorted([d-r for d in Ds]+prev)
    assert all(v-u>=62 for u,v in zip(allfront,allfront[1:]))
    if rows: assert min(y for k,o,y,z,v,w,d,n in rows)>max(allfront)+200
    N=Y+1000
    p=2*N+r-f-2*Q-2*K-2*P
    assert p>=K+P and N>max(allfront)+256
    if not P:
        assert (phi+nhigh*nlow)%2==(sum(L*(74+t-r) for k,L,o,t in data if o)+nhigh*nlow)%2
        if all(L%2==0 for k,L,o,t in data if o):assert not (phi+nhigh*nlow)%2
    return N,p,rows
def physical(case,r,flip):
    f=2;k=512
    o=int(case in ("T","U"))
    L=100*k*k+int(case!="U")
    P=int(case=="O")
    theta=flip*(case=="T")
    N,p,A=lay(f,P,[(k,L,o,theta)],r,flip*P)
    # Each unnamed rank is a default P head, quota 2 or 3.
    D=bytearray([2+P])*N; C=bytearray([2+P])*(N+r)
    # The ordinary seed is edge 0--k in high; demand 0 at root and 5 at k.
    D[0]=0; D[k]=5
    Y=A[0][2]; holes=[]
    def mark(T,i,width):
        assert T[i]==2+P
        T[i]=width
        if width==0:holes.append(2*i if T is D else 2*(i-r)+1)
    if P:
        a,b=512*f+128,512*f+256+flip
        mark(D,a,0);mark(D,b,0);mark(D,a+b,1)
        assert {a+b-a,a+b-b,a+b}=={a,b,a+b}
    # Verify every chain contact as a pair of equally spaced sequences.
    for step,odd,y,z,v,w,d,n in A:
        mark(D,y,0);mark(C,w,0);mark(C,d,P)
        assert D[y+k:z+1:k]==C[v:w:k]==bytearray([2+P])*n
        D[y+k:z+1:k]=C[v:w:k]=bytearray([2-odd])*n
        assert D[y+k] and C[v] and D[z] and C[w-k]
    if case=="X":
        j=N-200+r+flip
        assert C[j]==2
        C[j]=1
    if case=="F":
        j=Y+k*k+1
        while ((j-Y)%k in range(1,9) or (j+1-Y)%k in range(1,9)):j+=1
        assert D[j]==D[j+1]==2
        D[j+flip]=1
    assert D.count(0)+C.count(0)==1+len(holes)
    def Q(i):
        return D[i//2] if i%2==0 else C[i//2+r]
    for h in holes:
        assert Q(h)==0 and all(Q(i)>=2 for i in [*range(h-6,h),h+1])
    assert all(Q(i)>=2 for i in range(2*N-6,2*N))
    D[0]+=1
    def parity(T):
        return sum(T.count(j) for j in (1,3,5))%2
    phi=parity(D[1::2])+parity(C[1+r::2])+(parity(D)^1)*(parity(C)^(C[0]%2 if r else 0))
    return phi%2,2*N+r-1,len(holes)
def run(dense=False):
    rnd=Random(20261214)
    nt=nc=nr=0
    for z in (1,2,3,6,15):
        f=z+1
        for test in range(4):
            keys=list(range(512,512*f,512));rnd.shuffle(keys)
            V=[]
            for k in keys:
                L=100*k*k+(0 if test==0 else 10**30 if test==3 else rnd.randrange(k*k))
                V.append((k,L,rnd.randrange(2),rnd.randrange(2)))
            for r in (0,1):
                for P in (0,1):
                    N,p,A=lay(f,P,V,r,r*P)
                    nt+=1;nc+=len(A);nr+=2*sum(L for k,L,o,t in V)
    print("compact",nt,nc,nr)
    if dense:
        total=holes=boards=0
        for r in (0,1):
            for case in "XOFTEU":
                X=[]
                for flip in range(1+(case not in "EU")):
                    val,t,h=physical(case,r,flip)
                    X.append(val);total+=t;holes+=h;boards+=1
                assert sorted(X)==([0,1] if len(X)>1 else [0]),(r,case,X)
                print("dense",case,r,X)
        print("core",boards,total,holes)
if __name__=="__main__":run('--dense' in sys.argv)
