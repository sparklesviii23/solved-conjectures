from itertools import product
from math import gcd,isqrt

def divisor(n):
    return next((d for d in range(2,isqrt(n)+1) if n%d==0),1)

def row(p,q):
    return 2*(p+q+2),q+2-2*p,2*q-p-2,p+q-1

def coefficients(a,b):
    p,q=a;r,s=b
    u,v,w,x=row(p,q); y,z,i,j=row(r,s)
    return 9*p*q*r*s-u*y,-z*w,-v*i,9-x*j

def mul(A,B):
    a,b,c,d=A;w,x,y,z=B
    return a*w+b*y,a*x+b*z,c*w+d*y,c*x+d*z

def T(d):
    return (0,d,1,1)

small=(3,5,7,11)
shapes=lambda p:((1,p),(p,1))
cap=48
exceptions=[]
for P in small:
    for orient1,orient2 in product(range(2),repeat=2):
        a=shapes(P)[orient1]
        const=coefficients(a,shapes(0)[orient2])
        lead=tuple(v-u for u,v in zip(const,coefficients(a,shapes(1)[orient2])))
        for first in (1,2):
            h=1
            while ((5*P-12)<<h)<=12*P:
                z=(-1)**h; q=1<<h
                A=q*lead[0]+z*lead[first]
                B=q*const[0]+z*const[first]
                C=q*lead[3-first]+z*lead[3]
                D=q*const[3-first]+z*const[3]
                if not A:
                    exceptions.append((P,orient1,orient2,first,h))
                    assert (B,C,D)==(-135,9,-9)
                else:
                    cap=max(cap,(2*abs(B)+abs(A)-1)//abs(A),
                            abs(B)*(2*(abs(C)+abs(D))//abs(A))+abs(D))
                h+=1
assert cap==6993 and exceptions==[(3,0,1,1,1),(3,1,0,2,1)]
primes=tuple(p for p in range(3,cap+1,2) if divisor(p)==1)
labels=[((1,1),(p,q)) for p,q in product((3,5,7),repeat=2)]
labels += [(a,b) for P in small for Q in primes for a in shapes(P) for b in shapes(Q)]
tested=actual=total=largest_depth=0
for a,b in labels:
    J,K,L,M=coefficients(a,b)
    S=abs(K)+abs(L)+abs(M)
    if 2*abs(J)>S:
        continue
    short=(S//abs(J)).bit_length()-1
    long=((max(abs(K),abs(L))<<short)+abs(M)).bit_length()-1
    tested+=1
    for h,k in product(range(1,long+1),repeat=2):
        if min(h,k)>short:
            continue
        word=(*a,*((2,)*h),*b,*((2,)*k))
        P=(1,0,0,1);t=1
        for d in word:
            P=mul(T(d),P);t*=d
        if (t-P[0])*(t-P[3])!=P[1]*P[2]:
            continue
        total+=1
        largest_depth=max(largest_depth,h,k)
        u,v=P[1],t-P[0]
        g=gcd(u,v)
        x,y=u//g,v//g
        if x<=0 or y<=0 or x%2!=1 or y%2!=0:
            continue
        start=(x,y)
        for i,d in enumerate(word):
            if divisor(x+y)!=d:
                break
            x,y=y,(x+y)//d
            assert gcd(x,y)==1
            if (i==len(word)-1 or i==len(a)+h-1):
                if not (x%2==1 and y%2==0):
                    break
            elif y%2!=1:
                break
        else:
            actual+=int((x,y)==start)
assert len(primes)==898 and tested==3676 and total==36 and largest_depth==4 and actual==0
print("cap",cap,"primes",len(primes),"checked",tested,"matrix candidates",total,"cycles",actual)


# Independent finite checks used by the paper.
from fractions import Fraction as F

vertex_margins = [[], []]
for x,y,z in product((F(0),F(1,3)), repeat=3):
    j=9-4*(1+3*x)*(y+z+2*y*z)
    b=y+2*y*z-2*z
    c=2*y-z-2*y*z
    m=9*x*y*z-y-z+y*z
    for i,(k,l) in enumerate(((b*(2-3*x),c),(b,c*(2-3*x)))):
        value=108*(j-(abs(k)+abs(l))/2-abs(m)/4)
        assert value.denominator==1 and value>0
        vertex_margins[i].append(int(value))
assert vertex_margins==[[972,729,747,555,972,621,621,186],
                        [972,747,729,555,972,621,621,186]]

seen={}
path=[]
pair=(1,1)
while pair not in seen:
    seen[pair]=len(path)
    path.append(pair)
    x,y=pair
    pair=y,(x+y)//divisor(x+y)
cycle=path[seen[pair]:]
assert len(cycle)==18 and sum(x%2==0 for x,y in cycle)==4
print("exact label-count vertices and (1,1) exceptional trajectory passed")

