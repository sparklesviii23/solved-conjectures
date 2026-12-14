"""Independent, exact tests of the determinant and complementary disk formulas."""
from fractions import Fraction as F
from itertools import product
if not __debug__:raise RuntimeError('Assertions required')
# Write all entries of the qubit Gram matrix as (integer+i integer)/2.
def prod(a,b):return (a[0]*b[0]-a[1]*b[1],a[1]*b[0]+a[0]*b[1])
def cn(a):return a[0],-a[1]
def v2(a):return a[0]**2+a[1]**2
def trace3(A):return sum(prod(A[i][j],prod(A[j][k],A[k][i]))[0] for i,j,k in product(range(len(A)),repeat=3))
def det(G,q):
    # unit diagonal, cyclic off-diagonals G/q
    x,y,z=G
    return 1-F(sum(map(v2,G)),q*q)+F(2*prod(x,prod(y,z))[0],q**3)
def test(z):
    n=len(z);p=range(n)
    for i,j in product(p,repeat=2):
        assert z[i][j]==cn(z[j][i]) and z[i][i]==(2,0)
        for t in (0,1):
            assert sum(z[i][k][t] for k in p)==0
            assert sum(prod(z[i][k],z[k][j])[t] for k in p)==n*z[i][j][t]
    U=[[(1+a,b) for a,b in row] for row in z]
    nu=sum(F(v2(g)**2,81) for row in U for g in row)/n**2-F(1,6)
    MM=[[prod(g,g) for g in row] for row in U]
    NN=[[(v2(g),0) for g in row] for row in U]
    M3=F(trace3(MM),(9*n)**3);N3=F(trace3(NN),(9*n)**3)
    mu=sum(F(v2(g)**2,16) for row in z for g in row)/n**2
    tau=sum(F(g[0]**2,4) for row in z for g in row)/n**2
    rho=sum(F(g[0]*v2(g),8) for row in z for g in row)/n**2
    D1=D2=AD=BD=F(0)
    for i,j,k in product(p,repeat=3):
        pairs=((i,j),(j,k),(k,i))
        Z=[z[r][s] for r,s in pairs]
        D=det([U[r][s] for r,s in pairs],3)
        A=3-sum(F(v2(g),4) for g in Z);B=3-sum(F(g[0],2) for g in Z)
        D1+=D;D2+=D*D;AD+=A*D;BD+=B*D
        assert D>=0
        for a in (F(1,6),F(1,3),F(1,2),F(4),F(7,3)):
            b=(1-a)/2;f=a*a+2*b*b;s=(1-f)/2;h=b/(b+2*a)
            # M is the sum of three weighted kets. Its Gram has
            # diagonal f/3 and cyclic off-diagonals (a^2+b^2 Z)/3.
            pairsum=sum(((f*f-(a*a+b*b*x)**2-b**4*y*y)/9) for x,y in Z)
            assert pairsum==s*s*(4*h*h*A+(1-h)**2*B)/9
            assert a*b*b*2==s*s*(1-h)*(1+3*h)/2
            gram=[(a*a+b*b*x,b*b*y) for x,y in Z]
            assert D*a*a*b**4==f**3*det(gram,f)/27
    assert D1==F(2*n**3,9)
    assert D2/n**3==2*(M3+N3)-F(1,18)-nu
    assert D2/D1>=F(931,2376)
    assert AD/D1==1+2*mu+2*rho and BD/D1==3+2*tau+2*rho
    print('n',n,'nu',nu,'rho',rho,'D-mean',D2/D1,'A-mean',AD/D1,'B-mean',BD/D1)
w=[(1,0),(0,1),(-1,0),(0,-1)]
def frame(q):
    z=[]
    for i in range(4):
        row=[]
        for j in range(4):
            x,y=prod(w[-i*q%4],w[j*q%4])
            row.append((4*(i==j)-1-x,-y))
        z.append(row)
    return z
test(frame(1))
test(frame(2))
for r in (1,2):
    g=frame(r)
    test([[prod(g[i%4][j%4],(1,0) if i//4==j//4 else (-1,0)) for j in range(8)] for i in range(8)])
print('PASS')
