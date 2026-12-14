from fractions import Fraction as f
from itertools import product
from math import factorial
def add(x,y):
    return [a+b for a,b in zip(x,y)]
def mul(x,y):
    z=[0]*len(x)
    for i,a in enumerate(x):
        for j,b in enumerate(y[:len(x)-i]):
            z[i+j]+=a*b
    return z
def scale(x,s):
    return [a*s for a in x]
def inverse(x):
    r=[0]*len(x)
    for i,a in enumerate(x):
        r[i]=(int(i==0)-sum(r[j]*x[i-j] for j in range(i)))*f(1,x[0])
    return r
def powr(x,e):
    v=[1]+[0]*(len(x)-1)
    if e<0:x,e=inverse(x),-e
    for i in range(e):v=mul(v,x)
    return v
def adds(X):
    z=[0]*len(X[0])
    for x in X:z=add(z,x)
    return z
def eval_(b,C=(-3,-1,1,3)):
    p=len(C)-1
    x=[[f((p*c)**j,factorial(j))for j in range(5)]for c in C]
    S=adds(x)
    W=[add(S,scale(y,-1)) for y in x]
    X=adds([mul(y,z)for y,z in zip(x,W)])
    mu=mul(inverse(X),adds([mul(y,mul(z,z)) for y,z in zip(x,W)]))
    v=[[1,0,0,0,0]]*len(C)
    for i,a in enumerate(b):
        y=[mul(mul(x[j],t),powr(W[j],a-1+(i==0)+(i+1==len(b)))) for j,t in enumerate(v)]
        F=adds(y)
        v=[add(F,scale(t,-1))for t in y]
    return mul(inverse(mul(X,powr(mu,sum(b)))),F)
def pred(b):
    x=[i for i,m in enumerate(b) for _ in range(m)]
    v=-f(1,3)
    a2=a4=0
    for i,l in product(range(len(x)),repeat=2):
        if i>=l:continue
        d=x[l]-x[i]
        D=l-i-1-4*d
        S=sum((-3)**(x[k]-x[j]) for j in range(i+1,l) for k in range(j+1,l))
        a2+=v**d
        a4+=v**d*(8*D**2-12*D+104*d+25*S)
    return a2,a4

def pred2(b):
    x=[i for i,m in enumerate(b) for _ in range(m)]
    n=sum(b)+2
    v=-f(1,2)
    a2=a4=0
    for i,l in product(range(len(x)),repeat=2):
        if i>=l:continue
        d=x[l]-x[i]
        D=l-i-1-3*d
        S=sum((-2)**(x[k]-x[j]) for j in range(i+1,l) for k in range(j+1,l))
        a2+=v**d
        a4+=v**d*(29*D**2+(10*n-29)*D+174*d+116*S)
    return a2,a4
def check():
    from itertools import combinations
    h=eval_([2])[4]
    c=0
    for n in range(1,5):
        for b in product(range(1,4),repeat=n):
            E=eval_(b)
            u,v=pred(b)
            assert E==[1,0,u*5,0,h*u+v]
            S=0
            u,v=pred2(b)
            for J in combinations(range(4),3):
                m=f(sum(J),3)
                C=[j-m for j in J]
                Y=eval_(b,C)
                R=eval_([2],C)
                S+=Y[4]-u*R[4]+2*(sum(b)+2)*m*(Y[3]-u*R[3])
            assert S==v*f(4,81),(b,S,v)
            c+=1
    print("verified",c)
if __name__=="__main__":check()
