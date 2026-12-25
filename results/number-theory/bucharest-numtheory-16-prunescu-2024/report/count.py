"""Counts for inline expression trees and shared arithmetic programs."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Expr:
    five:int=0
    six:int=0
    occurrences:int=0
    def op(self,b):
        global count
        count+=1
        if not isinstance(b,Expr):
            b=Expr()
        return Expr(self.five+b.five+1,self.six+b.six+1,self.occurrences+b.occurrences)
    __pow__=__rpow__=__add__=__radd__=__mul__=__rmul__=__sub__=__rsub__=__floordiv__=__rfloordiv__=op
    def __mod__(self,b):
        c=self.op(b)
        return Expr(2*c.five+1,c.six,2*c.occurrences)


def packed(rank):
    global count
    count=0
    n=Expr(0,0,1)
    t=n+1
    D,H=2**((t+1)**2),2**t
    B=D*H
    c=n*t if rank else n
    k=c+1 if rank else t
    A=B**k
    E=A**t
    g=8**(t**2)
    T=2**g
    F=g**t//(((T+1)**g//T**t)%T)
    b,a=B-1,A-1
    U,ell=a//b,E-1
    G=ell//b
    G1=(A*(c*B-k)+B)//(b**2)
    e=E**2
    R=(e+1-(a**(E*F))%e)//E-F*A
    kap=(D+F-1)//F
    m=2**ell
    M=m+m
    X=M**(m+1)
    Y=(X+1)**ell+1
    C,V,K,u=1+X*Y,Y+1,X**m-2,M-1
    u2=u**2
    def mask(x,y):
        J=C**y*V**(ell-y)//Y**x%Y
        res=J**m%K%M
        return res**E%u2//u
    j=H-1
    W=(mask(kap*R*G1,D*j*G)//D)%a
    J=B**t if rank else A
    delta=(A-B+1)*W%A-(J-B**2)//b
    y=H*U
    P=U-1-B-mask(delta+j*U,y)//H
    if not rank: return P%b
    S=P*U%A
    return k-(mask(S+(H-n)*U,y)//H)%b


def old_weight(x):
    # Equations (4), (6), (7), (8) of arXiv:2412.14594
    a,b=2*x,x
    z=(2**a+1)**a//2**(a*b)%(2**a)
    a,b=z,2**z
    gcd=(2**(a*b*(a*b+a+b))//((2**(a**2*b)-1)*(2**(a*b**2)-1))%(2**(a*b)))-1
    u=2**(z+1)-1
    return gcd**(z+1)%(u**2)//u

if __name__=='__main__':
    for rank in [True,False]:
        out=packed(rank)
        print('rank' if rank else 'count',count,out)
    print('original weight',old_weight(Expr(0,0,1)))
    print('original weight six',old_weight(Expr(0,1)).six-old_weight(Expr()).six)
    assert packed(True).five==58339133 and count==127
    assert packed(False).five==1666771 and count==104
    assert old_weight(Expr(0,0,1)).occurrences==530
    print('old literal tree lower bound',400*42*8*530)
