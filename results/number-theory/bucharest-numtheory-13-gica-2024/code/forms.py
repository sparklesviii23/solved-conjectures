# Find d<=Dmax such that every reduced primitive positive definite form (a,b,c) of
# discriminant -4d has b==0 and lambda(a*c)==+1 (Liouville). For such d, every prime p
# not dividing 4d with (-d/p)=1 is p = a x^2 + c y^2 (x,y>=1 once p>max(a,c)) with Omega(ac) even.
from math import gcd, isqrt
def Omega(n):
    c=0;q=2
    while q*q<=n:
        while n%q==0: n//=q;c+=1
        q+=1
    return c+(n>1)
def reduced_forms(D):  # D<0
    res=[]
    a=1
    while 3*a*a<=-D:
        for b in range(-a+1,a+1):
            if (b*b-D)%(4*a)==0:
                c=(b*b-D)//(4*a)
                if c<a: continue
                if b<0 and (a==c): continue
                if gcd(gcd(a,abs(b)),c)!=1: continue
                res.append((a,b,c))
        a+=1
    return res
good=[]
for d in range(1,5000):
    F=reduced_forms(-4*d)
    if all(b==0 and Omega(a*c)%2==0 for a,b,c in F):
        good.append((d,F))
for d,F in good: print(d,F)
