# Arithmetic certificate for dec14-caterpillar-finite.md. Python 3, no modules.
# Coefficient arrays in increasing powers of q.
def add(f,g,p=0):
    z=[0]*max(len(f),len(g))
    for i,c in enumerate(f):z[i]+=c
    for i,c in enumerate(g):z[i]+=c
    if p:z=[x%p for x in z]
    while z and z[-1]==0:z.pop()
    return z


def mul(f,g,p=0):
    z=[0]*(len(f)+len(g)-1)
    for i,x in enumerate(f):
        for j,y in enumerate(g):z[i+j]+=x*y
    return add(z,[],p)


def rem(f,g,p):
    while len(f)>=len(g):
        c=-f[-1]*pow(g[-1],-1,p)%p
        f=add(f,[0]*(len(f)-len(g))+[c*x for x in g],p)
    return f


def gcd(f,g,p):
    while g:f,g=g,rem(f,g,p)
    return mul(f,[pow(f[-1],-1,p)],p)


def q(a):return [0]*a+[1]


def disc(a,b,c):
    # Cubic z^3 - E z -2 q^(a+b+c); discriminant divided by 4.
    E=add(add(q(a+b),q(a+c)),q(b+c))
    return add(mul(mul(E,E),E),mul([-27],q(2*(a+b+c))))


def run():
    f=[1]
    for a,b,c,Z in [
      (0,1,2,[1,5,15,5,1]),
      (0,1,3,[1,2,6,13,23,12,5,1]),
      (0,2,3,[1,5,12,23,13,6,2,1])]:
        assert mul(Z,mul(q(3*(a+b)),[1,-2,1]))==disc(a,b,c)
        assert Z[0] and sum(Z)
        f=mul(f,Z,5)
    assert gcd(f,[i*f[i]%5 for i in range(1,len(f))],5)==[1]
    print("degree",len(f)-1,"gcd = 1 mod 5")


if __name__=="__main__":run()
