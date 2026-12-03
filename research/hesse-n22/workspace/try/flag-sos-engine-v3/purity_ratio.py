"""Independent exact scalar cover for the ordered-switch and Gram/recovery portfolio."""
import json
from fractions import Fraction as F

def constants():
    w=F(74377460209,112500000000)
    h=F(1,3)+F(9985,10**12)*(-40946496*2+70214677*F(8,9))
    return w,F('.0004'),3*(h-F('.0189')-F('.09')-F('.0004')),3*(F('.0189')+F('.09')/3)

def vertices(v,left,right):
    R=3/(1-v)-2
    for M in (left,right):
        for k in ([0] if M==1 else range(1,9)):
            for theta in ([0] if M==R else [0,1]):
                yield M,k,theta

def raw(v,M,k,theta,j,e,L,D,H,lm,a_hi):
    t=(1-v)/3; R=3/(1-v)-2;g=t*(R-M)
    if j==8:return 0,0
    if j==0:return (1+lm*a_hi)*e*theta*g,0
    sj=M if j<k else 1
    gj=t*(R-sj)
    return (L[j]*(gj+lm*gj*gj)+(1+lm*a_hi)*D[j]*((1-theta)*g-t*(sj-1)),
            (1+lm*a_hi)*((D[j]+H[j])*theta*g+D[j]*(1-t)*(sj-1)))

def check_leaf(v,left,right,al,ah,d):
    lm=F(d['lambda']);assert 0<=lm<=1/(3/(1-v)-2)
    amin=al*al+(1-al)**2
    w,u,A,B=constants();e=F(d['eps'])
    L,D,H=(list(map(F,d[key])) for key in ('L','D','H'))
    assert e>=0 and all(len(row)==9 for row in (L,D,H))
    for l,dd,hh in zip(L,D,H):
        x=e-l
        assert 0<=x<=e and dd>=x and hh>=x and (dd-x)*(hh-x)>=x*x
    cases=list(vertices(v,left,right))
    assert len(d['caps'])==len(cases)==len(d['slopes'])
    count=0;margin=F(1)
    for (M,k,theta),cap,row in zip(cases,map(F,d['caps']),d['slopes']):
        assert cap>=0
        slopes=list(map(F,row));assert len(slopes)==9
        for j in range(9):
            line,edge=raw(v,M,k,theta,j,e,L,D,H,lm,ah)
            assert slopes[j]>=line+(edge-cap if j==0 else max(0,edge-cap))
        a=sum(slopes[:k])/k if k else 0;b=sum(slopes[k:])/(9-k)
        vh=sum((x-a)**2 for x in slopes[:k]);vl=sum((x-b)**2 for x in slopes[k:])
        def gain(z):
            p=z/k if k else 0;r=(1-z)/(9-k);s=1+(M-1)*z
            G=(w-v+3*u*v*(z*p+(1-z)*r))*s+v*(M*z*(A*p*p+B*p)+(1-z)*(A*r*r+B*r))
            return G-cap+e*(1+lm*amin)-3*(a*z+b*(1-z))
        stack=[(max(F(0),1-F(9-k,3)),min(F(1),F(k,3)),0)]
        while stack:
            x,y,depth=stack.pop();h=(y-x)/3
            p=x/k if k else 0;r=(1-y)/(9-k);s=1+(M-1)*x
            loss=9/(4*v)*(vh/(M*(B+2*A*p)+3*u*s)+vl/(B+2*A*r+3*u*s))
            f0,f1,f2,f3=(gain(x+i*h) for i in range(4))
            l=27*f1-8*f0-f3;m=27*f2-f0-8*f3
            low=min(f0,(2*l-m)/18,(2*m-l)/18,f3)-loss
            if low>0:
                count+=1;margin=min(margin,low)
            else:
                assert depth<50
                z=(x+y)/2;stack.extend(((x,z,depth+1),(z,y,depth+1)))
    return count,margin
def verify(d):
    v=F(d['v']);R=3/(1-v)-2
    assert 0<v<1
    def walk(node,l,h,a,b):
        if 'split' not in node:return check_leaf(v,l,h,a,b,node)
        axis,t=node['split'];t=F(t)
        if axis=='M':
            assert l<t<h
            c=walk(node['left'],l,t,a,b);e=walk(node['right'],t,h,a,b)
        else:
            assert axis=='eig' and a<t<b
            c=walk(node['left'],l,h,a,t);e=walk(node['right'],l,h,t,b)
        return c[0]+e[0],min(c[1],e[1])
    return walk(d['tree'],F(1),R,F(1,2),F(1))
