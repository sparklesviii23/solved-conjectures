"""Exact rational verification of the symmetric compression in its eigenbasis."""
from fractions import Fraction as F
from itertools import product

def entry(row,col):
    # S (|0><0| tensor diag(0,1/2,-1/2)) S, in units of anisotropy.
    eig=[F(0),F(1,2),F(-1,2)]
    i,j=row;k,l=col
    return sum(eig[b]/4 for a,b in ((i,j),(j,i)) for c,d in ((k,l),(l,k))
               if a==c==0 and b==d)
def main():
    inds=list(product(range(3),repeat=2))
    K={(x,y):entry(x,y) for x in inds for y in inds}
    assert sum(K[x,x] for x in inds)==0
    assert sum(q*q for q in K.values())==F(1,8)
    # On each symmetric product of basis 0 with basis j its two equal entries
    # give eigenvalue +/-1/4. All other product coordinates vanish.
    for x,y in K:
        same=sorted(x)==sorted(y)
        target=F(1,8) if same and sorted(x)==[0,1] else -F(1,8) if same and sorted(x)==[0,2] else 0
        assert K[x,y]==target
    v=F(3,4);m=F(1,4);X=F(215,576)
    assert 1-X==(F(2,3)+m/2)**2
    assert (2*(1-v)-v*m)/3==(1-F(2,3)-m/2)/2
    print('Symmetric-square coefficient 1/8 and coherence gate 215/576 verified.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
