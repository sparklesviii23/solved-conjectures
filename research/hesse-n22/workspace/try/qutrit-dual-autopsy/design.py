"""Evaluate the defect, determinant and related tests with one independent cost mark."""
from moments import *
from five import parts
import four, collapse
def times(A,B):
    return [(u*v,x+y) for u,x in A for v,y in B]
def plus(*args):
    return sum(args,[])
one=[(1,())]
def c(a,v):return [(a*b,x) for b,x in v]
def overlap(i,j):return [(1,four.eg(i,j)+four.eg(j,i))]
def cycle(i,j,k):return [(1,four.eg(i,j)+four.eg(j,k)+four.eg(k,i))]
def det(i,j,k):return list(four.detterms((i,j,k),(i,j,k)))
def square(a):return times(a,a)
def cut(A,p):
    ans={}
    for b,x in A:
        y=tuple(4*p[h//4]+p[h%4] for h in x if p[h//4]!=p[h%4])
        four.push(ans,four.canon(0,four.mon(-1,-1,y)) if max(p)==3 else min(four.edge(y),four.star(y)),b)
    return ans
def form(n,A,select=lambda p:True):
    trio=[];quart={}
    for p in parts(n):
        if not select(p):continue
        d=max(p)+1
        for y,b in cut(A,p).items():
            if d==4:four.push(quart,y,b)
            else:
                e=tuple(p.count(j) for j in range(3))
                den=math.prod(range(7,10-d))
                trio.append((e,0,collapse.convert((-1,-1,y),[0,1,2])*Q(b,den)))
    return m.writefields(m.fields(trio)),quart
def avg(d,n,A,select=lambda p:True):
    a,b=form(n,A,select)
    return (value(d[3],a)+value(d[4],b))/(9**n*triple(d,m.U,m.I)/504)
def stats(d):
    x=overlap(1,2);D=det(1,2,3);B=cycle(1,2,3)
    x0=overlap(0,1);D0=det(0,1,2)
    S=plus(x,overlap(2,3),overlap(1,3))
    h=plus(S,c(Q(-3,4),one))
    nu=avg(d,3,square(x))-1/6
    collision=avg(d,3,one,lambda p:p[1]==p[2])
    print("nu",nu,"collision",collision,"slack",nu-9/16*(collision-1/9))
    tests={"1":(3,one,1),"x":(3,x,1/3),"x^2":(3,square(x),1/6),"x^3":(3,times(x,square(x)),.1),
       'D':(4,D,2/9),'D^2':(4,square(D),1/12+5*nu**2),'Dh':(4,times(D,h),-nu),
       'Dh^2':(4,times(D,square(h)),3*nu),
       '1-Re(B²)':(4,plus(one,c(-1,square(B))),1-1/36-nu/3),
       '1-|B|²':(4,plus(one,c(-1,times(B,cycle(1,3,2)))),1-1/24-nu/6-1.5*nu**2),
       'marked x':(2,x0,1/3),'marked x²':(2,square(x0),1/6),
       'marked D':(3,D0,2/9),'marked D²':(3,square(D0),1/12)}
    for t,(n,A,b) in tests.items():
        try:
            a=avg(d,n,A)
            print(f"{t:13s} {a:.9f} ref {b:.9f} diff {a-b:.7g}")
        except KeyError as e:print(t,'missing',e)
if __name__=="__main__":stats(dual(sys.argv[1]))
