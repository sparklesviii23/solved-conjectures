"""Integer matrices for the nonsplit square, using coordinates (i,j) -> 3*i+j."""
def matrix(n,f):
    return [[f(i,j) for j in range(n)] for i in range(n)]

def add(A,B,c=1):
    return [[x+c*y for x,y in zip(u,v)] for u,v in zip(A,B)]

def mul(A,B):
    return [[sum(x*y for x,y in zip(u,v)) for v in zip(*B)] for u in A]

def tensor(A,B):
    return matrix(9,lambda i,j:A[i//3][j//3]*B[i%3][j%3])

def unit(r,c):
    return matrix(3,lambda i,j:int((r,c)==(i,j)))

I=matrix(3,lambda i,j:int(i==j))
J=tensor(I,I)
flip=matrix(9,lambda i,j:int((i%3,i//3)==(j//3,j%3)))
sym=add(J,flip)
alt=add(J,flip,-1)
zero=matrix(9,lambda i,j:0)
X,Y=unit(0,1),unit(0,2)
assert mul(X,Y)==mul(Y,X)
for i in range(3):
    for j in range(3):
        M=unit(i,j)
        D=add(tensor(M,I),tensor(I,M))
        assert mul(alt,mul(D,sym))==zero
        assert mul(sym,mul(D,alt))==zero
Z=tensor(X,Y)
assert mul(alt,mul(Z,sym))==zero
print("All primitive operators preserve both summands. Z preserves the symmetric square.")
v=[row[5] for row in mul(Z,alt)]
assert v==[1]+[0]*8
print("Z(e2 tensor e3 - e3 tensor e2) =",v)
