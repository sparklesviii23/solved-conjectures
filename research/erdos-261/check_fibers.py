"""Finite tests of the fiber, Fourier and collision moment calculations."""
from collections import Counter
from cmath import exp, pi
from fractions import Fraction
from itertools import product
from math import cos
from random import Random
from check_exact import D

def tables(t,c):
    n=1<<t
    outs=[(D(x)-c*x)%n for x in range(n)]
    even=Counter(outs[::2])
    odd=Counter(outs[1::2])
    counts=[even[r]+odd[r] for r in range(n)]
    z=[(even if x%2 else odd)[r] for x,r in enumerate(outs)]
    return outs,counts,z

def moment(a,r):
    return Fraction(sum(v**r for v in a),len(a))

def test_moments():
    allm=[]
    tested=0
    for t in range(10):
        n=1<<t
        Ms=[]
        for c in range(n):
            out,A,Z=tables(t,c)
            vals=[moment(A,r) for r in range(6)]
            Ms.append(vals)
            if not t:
                continue
            B=moment(Z,2)
            H=moment(Z,1)
            assert vals[2]==H+allm[t-1][(c-1)%(n//2)][2]
            assert vals[3]==3*B+allm[t-1][(c-1)%(n//2)][3]
            cross=H
            for b in range(1,t):
                _,_,Zb=tables(t-b,c-b)
                cross+=Fraction(sum(Z[x]*Zb[x>>b] for x in range(n)),n)
                for r in range(2,6):
                    assert vals[r]<=allm[b][c%(1<<b)][r]*allm[t-b][(c-b)%(1<<(t-b))][r]
            assert cross==B
            for x in range(n):
                y=x
                assert A[out[x]]>=1+Z[x]
            tested+=1
        allm.append(Ms)
        if t:
            for r in range(2,6):
                b=(t+1)//2
                j=t-b
                U=max(v[r] for v in allm[b])
                V=max(v[r-1] for v in allm[j])
                inc=sum(v[r] for v in Ms)/n-sum(v[r] for v in allm[t-1])/(n//2)
                assert inc<=r*r*U*V
    print("moment recurrences and block inequalities",tested)

def test_cube():
    cases=0
    for t in range(1,5):
        n=1<<t
        avg=0
        for c in range(n):
            _,a,_=tables(t,c)
            _,prev,_=tables(t-1,c)
            f=[a[y]-prev[y%(n//2)] for y in range(n)]
            hat=[sum(v*exp(-2j*pi*y*b/n) for y,v in enumerate(f))/n for b in range(n)]
            for b in range(n):
                expected=0
                if b%2:
                    expected=1
                    for j in range(1,t+1):
                        expected*=cos(pi*(j+c-t)*b/(1<<j))**2
                assert abs(abs(hat[b])**2-expected)<1e-8
                avg+=abs(hat[b])**4/n
            direct=0
            four=0j
            abs_sum=0
            for x,y,z,w in product(range(n),repeat=4):
                p,q,r,s=(y+z-x)%n,(y+w-x)%n,(z+w-x)%n,(y+z+w-2*x)%n
                assert (p+q-s)%n==y and (p+r-s)%n==z and (q+r-s)%n==w and (p+q+r-2*s)%n==x
                direct+=f[x]*f[y]*f[z]*f[w]*f[p]*f[q]*f[r]*f[s]
                term=hat[x]*hat[p]*hat[q]*hat[r]*(hat[y]*hat[z]*hat[w]*hat[s]).conjugate()
                four+=term
                abs_sum+=abs(term)
            assert abs(four-direct/n**4)<1e-7 and abs(four)<=abs_sum+1e-7
            cases+=1
        assert avg<=(.75**(t-1))+1e-8
    print("Fourier weights and U^3 dual identities",cases)

def test_lifts():
    rng=Random(261)
    for it in range(1400):
        t=rng.randrange(4,11)
        b=(t+1)//2
        n=1<<b
        m=1<<(t-b)
        c0=rng.randrange(n)
        w=rng.randrange(m)
        c=c0+n*w
        x=rng.randrange(n)
        i=rng.randrange(1,t)
        j=rng.randrange(b+1,t+1)
        masks=1<<(j-b)
        val=lambda r: D(r)-c0*r
        low=val(x)%n
        h=lambda r:(val(r)-low)//n
        ylist=[r for r in range(n) if (r^x)%2==1 and val(r)%n==low]
        _,a,_=tables(t-b,c0-b)
        _,a1,_=tables(j-b,c0-b)
        _,a0,_=tables(j-b-1,c0-b)
        _,_,Z1=tables(j,c)
        _,_,Z0=tables(j-1,c)
        _,_,Zn=tables(t-i,c-i)
        def delta(A):
            return Z1[A%(1<<j)]-Z0[A%(1<<(j-1))]
        direct=sum(delta(x+n*X)*Zn[(x+n*X)>>i] for X in range(m))
        if i<b:
            zlist=[r for r in range(n) if ((r^x)&((1<<(i+1))-1))==(1<<i) and val(r)%n==low]
        else:
            weighted=[0]*m
            for X in range(m):
                weighted[(D(X)-(c0-b)*X)%m]+=Zn[X>>(i-b)]
        calc=0
        for s in range(m):
            first=sum(a1[(s+w*y-h(y))%masks]-a0[(s+w*y-h(y))%(masks//2)] for y in ylist)
            if i<b:
                other=a[(s+w*x-h(x))%m]*sum(a[(s+w*z-h(z))%m] for z in zlist)
            else:
                other=weighted[(s+w*x-h(x))%m]
            calc+=first*other
        assert calc==direct
    print("ordered pair and triple lifts",it+1)

def test_cut():
    for m in range(2,15):
        a=(m+1)//2
        t=m-a
        n=1<<m
        classes=set()
        for x in range(1,1<<a,2):
            h=D(x)*pow(x,-1,n)%n
            _,cnt,_=tables(t,h-a)
            seen={D(z)*pow(z,-1,n)%n for z in range(x,n,1<<a)}
            assert all((v-h)%(1<<t)==0 for v in seen)
            assert len(seen)==sum(v>0 for v in cnt)
            classes.update(seen)
        assert classes=={D(z)*pow(z,-1,n)%n for z in range(1,n,2)}
    print("endpoint image projection through",m,"bits")

if __name__=="__main__":
    test_moments()
    test_cube()
    test_lifts()
    test_cut()
