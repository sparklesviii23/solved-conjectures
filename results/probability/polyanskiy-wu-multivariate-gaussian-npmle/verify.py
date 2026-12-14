"""Differentiate a moving projection in rational arithmetic using dual numbers."""
from fractions import Fraction


class Dual:
    def __init__(self,x,dx=0):
        self.x, self.dx = Fraction(x), Fraction(dx)

    def __add__(self,b):
        return Dual(self.x+b.x,self.dx+b.dx)

    def __sub__(self,b):
        return Dual(self.x-b.x,self.dx-b.dx)

    def __mul__(self,b):
        return Dual(self.x*b.x,self.x*b.dx+self.dx*b.x)

    def __truediv__(self,b):
        return Dual(self.x/b.x,(self.dx*b.x-self.x*b.dx)/(b.x*b.x))


def dot(a,b):
    return sum((x*y for x,y in zip(a,b)),Dual(0))


def projection(columns):
    # Orthogonalize instead of differentiating the inverse Gram formula.
    orth = []
    for c in columns:
        for v in orth:
            factor = dot(c,v)/dot(v,v)
            c = [x-factor*y for x,y in zip(c,v)]
        orth.append(c)
    size = len(columns[0])
    return [[Dual(int(i==j))-sum((v[i]*v[j]/dot(v,v) for v in orth),Dual(0))
             for j in range(size)] for i in range(size)]


for d in (1,2,3):
    n = 2**d+3
    tests = 0
    for axis in range(d):
        for row in range(n):
            pts = [[Dual(Fraction((i+1)**(2**j),n**(2**j)),int(i==row and j==axis))
                    for j in range(d)] for i in range(n)]
            cols = [[Dual(1) for x in pts]]
            for j in range(d):
                cols += [[v*x[j] for v,x in zip(col,pts)] for col in cols]
            proj = projection(cols)
            for col in cols:
                for r in proj:
                    y = dot(r,col)
                    assert y.x == 0 and y.dx == 0
                    tests += 1
    print("Dimension",d,tests,"projection and derivative identities passed")
