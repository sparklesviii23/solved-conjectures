"""Finite field checks of operator coefficients against explicit symmetric tensors."""
from itertools import combinations,product
from spin import kernel2
p=65537
def dot(x,y):return sum(a*b for a,b in zip(x,y))%p
def ket(x,y,z,t):
    s=x*x+y*y+z*z+t*t
    return tuple(tuple(a*pow(1+s,-1,p)%p for a in (1-s,2*(x+i*y),2*(z+i*t))) for i in (256,-256))
def check(v):
    edge=[dot(v[i][1],v[j][0]) for i,j in ((0,1),(1,0),(1,2),(2,1),(2,0),(0,2))]
    def evalp(z):
        a=0
        for key,c in z.items():
            b=c.numerator*pow(c.denominator,-1,p)%p
            for i,h in enumerate(edge):b=b*pow(h,key>>(4*i)&15,p)%p
            a+=b
        return a%p
    def vec(j,t,side):
        if t==0:return v[j][side][1:]
        x,y=v[j][1-side][1:]
        return (-y,x)
    def tensor(j,t,side):
        vals=[]
        for bits in product(range(2),repeat=m+n):
            r=0
            for ids in combinations(range(m+n),m-t):
                a=1
                for i,k in enumerate(bits):a=a*vec(j,int(i not in ids),side)[k]%p
                r+=a
            vals.append(r%p)
        return vals
    for m,n,t,l,j,k in product([1,2],[0,1],[0,1],[0,1],[1],[1,2]):
        H=kernel2(m,n,t,l,j,k)
        def term(a,b,d,f,r,s):
            phase=m-n-1
            g=v[a][phase<0][0]*v[b][phase>=0][0]%p
            return pow(g,abs(phase),p)*dot(tensor(a,d,1),tensor(b,f,0))*vec(a,d,0)[r]*vec(b,f,1)[s]%p
        for r,s in product(range(2),repeat=2):
            h=(r==s)*evalp(H.c)+sum(evalp(b)*vec(a,0,0)[r]*vec(c,0,1)[s] for (a,c),b in H.B.items())
            assert (2*h-term(j,k,t,l,r,s)-term(k,j,l,t,r,s))%p==0,(m,n,t,l,j,k,r,s)
for x in [1,2,4,7,9]:
    check([ket(0,0,0,0),ket(x,1,2,3),ket(1,-2,x,0)])
print("PASS 160 operator comparisons modulo 65537")
