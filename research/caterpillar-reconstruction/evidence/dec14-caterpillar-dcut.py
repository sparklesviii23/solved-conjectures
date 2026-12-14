# Python 3 local consistency checks for dec14-caterpillar-dcut.md.
# Work with simultaneous residues, not with formal coefficient identities.
from itertools import combinations_with_replacement

def check(u):
    m=u+2
    powers=[(pow(-2,j,2**m),pow(-3,j,3**m)) for j in range(m+1)]
    def residues(f,*args):
        return tuple(f(-p,*(powers[i][p-2] for i in args))%p**m for p in (2,3))
    def L(x,s):return 1+x-s+x*s
    cases=0
    for w in (u+1,u+2):
        for d,t in ((u,w),(w,u)):
            for j in range(1,m+1):
                for kind in (0,1,2):
                    def test(x,y,z,q):
                        G=1-q if kind==1 else 1
                        F=1-q+x*q if kind==2 else G
                        return L(x,z)*G-L(x,y)*F
                    assert residues(test,d,t,j)!=(0,0)
                    cases+=1
    if u==1:return cases
    rhs={residues(lambda x,a,b:(1-x)*(1-a)*(1-b),i,j)
         for i,j in combinations_with_replacement(range(1,m+1),2)}
    for D in range(1,m+1):
        for t in range(1,m+1):
            # Keep or swap the two wings at the following label.
            for nearA in (0,1):
                for nearB in (0,1):
                    # Both candidates have a near and a far wing.
                    # The positive word's label i is on the near wing.
                    # Near/far is defined by counts before label i.
                    def result(x,a,d,j):
                        W=1-d+j*((x if nearA else d)-(1 if nearB else d*x))
                        return L(x,a)*W
                    assert residues(result,u,D,t) not in rhs
                    cases+=1
    return cases

if __name__=='__main__':
    print("local screens",sum(check(i) for i in range(1,81)))
