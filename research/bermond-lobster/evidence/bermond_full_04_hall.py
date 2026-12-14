"""Replay of 04_hall. Python 3.10+, assertions enabled.
Finite checks of cyclic assignment, two shifted banks, scalar and aperture.
No effective threshold for the asymptotic theorem is tested or implied.
"""
from random import Random
from collections import Counter
from itertools import product

def hall(f):
    # Realize zero-sum differences x_i-y_i=f_i in Z/L,
    # via Marshall Hall's result (algorithm from Mrazovic, section 5.9).
    L=len(f); assert L>0 and sum(f)%L==0
    x=list(range(L)); y=x[:]
    for i in range(1,L):
        if (x[i]-y[i]-f[i])%L==0:continue
        inv={v:k for k,v in enumerate(y)}
        seq=[0,i]
        seen={0,i}
        while True:
            prev,j=seq[-2:]
            goal=f[i] if j==i else x[j]-y[j]
            h=inv[(x[prev]-goal)%L]
            if h in seen:
                assert h==0 or h==i
                break
            seen.add(h);seq.append(h)
        x1=x[:]; y1=y[:]
        for j in range(1,len(seq)):
            x1[seq[j]]=x[seq[j-1]]
            y1[seq[j]]=y[seq[j+1] if j+1<len(seq) else h]
        x1[0]=x[seq[-1]]
        y1[0]=y[i if h==0 else 0]
        x,y=x1,y1
    assert sorted(x)==sorted(y)==list(range(L))
    assert all((u-v-d)%L==0 for u,v,d in zip(x,y,f))
    return x,y

def plan(a,entries):
    q=len(entries)
    S=sum(k for k,width in entries); u=S//q; assert q>a>u>=1
    ell=(S-u*q)//u
    L=q+ell+1
    z=u*L-S
    assert 1<=z<=u
    f=[z]+[k for k,c in entries]+[0]*ell
    x,y=hall(f)
    shift=x[0]
    E=[]; A=[]; B=[]
    for j,(i,o,k) in enumerate(zip(x,y,f)):
        i=(i-shift)%L; o=(o-shift)%L
        if i<o:
            assert i<a and L-a<=o and k>0
            A.append(i);B.append(o)
        else:
            assert j and i-o==k
            if k:E.append((i,o,k,entries[j-1][1]))
    assert 0 in A and len(A)==len(B)==u
    assert len(E)+len(A)==q+1
    return L,sorted(A),sorted(B),E,ell

def board(sets,a,f,m,r,mode,variant,test):
    assert m>=8 and m%2==0
    g=m-4
    lengths=[s[0]for s in sets]
    T=m*(2*a+32)-1
    gap=m*(2*f+max(lengths)-min(lengths)+a+200)+2*m*(T+2)
    Y=3*gap
    end=Y+2*gap+m*(T+2+max(lengths))
    N=end+260
    # all ordinary P widths even, odd, or mixed (one odd choice in reserve).
    pwidth=3 if mode==1 else 2
    D=bytearray([pwidth])*N; C=bytearray([pwidth])*(N+r)
    DH=bytearray(N); CH=bytearray(N+r)
    I=bytearray(N); J=bytearray(N+r)
    def high(j,score,width):
        assert 0<=j<N and 0<=score<N and not DH[j] and not I[score],(j,score)
        DH[j]=1;I[score]=1;D[j]=width
    def low(j,score,width):
        assert 0<=j<N+r and 0<=score<N+r and not CH[j] and not J[score]
        CH[j]=1;J[score]=1;C[j]=width
    # score zero here is just a placeholder at P, not an edge.
    for j in range(f):high(j*m,j*m,(j*3+test)%5)
    if mode==1:
        u=m*f+64; v=m*f+128+variant
        high(u+v,u+v,1)
        high(u,v,0);high(v,u,0)
    if mode==2:C[N-150+r+variant]=1
    debit=Counter()
    for j in range(m if len(sets)==2 else g):
        bank=int(j>=g)
        L,A,B,entries,ell=sets[bank]
        y=Y+(m-1-j)*T
        z=Y+(bank+1)*gap+j*(T+2)
        for i,o,k,c in entries:
            assert 0<k<a and i-o==k and (bank==0 or c>=2)
            high(y+i*m,y+o*m,c)
            low(z+o*m,z+i*m,c+2*(i%2))
        for i,h in zip(A,reversed(A)):
            d=z+i*m-y-h*m
            assert m*f+512<d<Y-512
            debit[d]+=1
            highlabel=y+h*m; score=z+i*m
            assert d+highlabel==score
            assert not DH[highlabel] and not J[score]
            DH[highlabel]=J[score]=1;D[highlabel]=0
        for i,h in zip(B,reversed(B)):
            d=z+i*m-y-h*m
            assert m*f+512<d<Y-512
            debit[d]+=1
            lowlabel=z+i*m; score=y+h*m
            assert lowlabel-d==score
            assert not CH[lowlabel] and not I[score]
            CH[lowlabel]=I[score]=1;C[lowlabel]=0
    for d,hits in debit.items():
        assert hits<=2 and not CH[d] and C[d]>=hits
        C[d]-=hits
    assert I==DH and J==CH
    # Remaining positions are filled by P heads paying their own positions.
    P=2*N+r-sum(DH)-sum(CH)+(mode==1)
    assert 2*N+r==f+P+2*(mode==1)+2*sum((g if k==0 else 4)*(len(v[1])+len(v[3]))for k,v in enumerate(sets))
    C1=C[r:]
    c=bytearray(2*N); c[::2]=D; c[1::2]=C1; c[0]+=1
    h=-1
    while True:
        h=c.find(0,h+1)
        if h<0:break
        assert h>=6 and h<2*N-7 and min(c[h-6:h])>=2 and c[h+1]>=2
    assert min(c[-6:])>=2
    R=sum(D)+sum(C1)
    # Difference of augmented output and input sums modulo 2.
    phi=(sum(D[1::2])+sum(C1[1::2])+sum(D)*sum(C1))%2
    sc=(sum(c[2::4])+sum(c[1::4])+(R+2)*sum(c[1::2]))%2
    assert phi==sc
    return phi,2*N+r-1,len(debit),sum(mark==2 for mark in debit.values()),c.count(0)

def main():
    hallcases=0
    for L in range(1,7):
        for pref in product(range(L),repeat=L-1):
            hall(list(pref)+[(-sum(pref))%L]); hallcases+=1
    rng=Random(722700)
    boards=edges=parents=shared=holes=0
    for test in range(6):
        a=6+test*2; f=2*a+1
        m=16 if test<5 else 32
        sets=[plan(a,[(rng.randrange(1,a),rng.randrange(1+kind,7)) for _ in range(3*a+test+kind)])for kind in range(1+test%2)]
        for r in (0,1):
            for mode in range(3):
                values=[]
                for variant in range(1+int(bool(mode))):
                    q,n,d,s,h=board(sets,a,f,m,r,mode,variant,test)
                    values.append(q)
                    boards+=1; edges+=n; parents+=d; shared+=s; holes+=h
                assert sorted(values)==list(range(1+int(bool(mode))))
    print("Hall",hallcases,"boards",boards,"edges",edges,"donors",parents,"shared",shared,"holes",holes)
if __name__=="__main__":main()
