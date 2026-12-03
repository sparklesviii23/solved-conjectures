"""One rational, irreducible qutrit tuple makes exactly 164 of 165 roofs fail."""
from fractions import Fraction as F
from itertools import combinations_with_replacement

AXES=[tuple(int(i==j) for j in range(9)) for i in range(3)]
I=tuple(map(sum,zip(*AXES)))
CENTERS=AXES+[tuple(F(x,3) for x in (1,1,1,1,0,1,0,1,0))]

def mul(z,w):
    a,b=z;c,d=w
    return a*c-b*d,a*d+b*c

def conj(z):
    return z[0],-z[1]

def dot(row,col):
    return tuple(map(sum,zip(*(mul(z,w) for z,w in zip(row,col)))))

def project(col):
    a=[x*x+y*y for x,y in col]
    norm=sum(a)
    assert norm>0
    for i,z in enumerate(col):
        for w in col[i+1:]:
            a.extend(mul(z,conj(w)))
    return tuple(F(t,norm) for t in a),norm

def contact():
    rows=[[(int(i==j),0) for j in range(9)] for i in range(3)]
    denom=1
    for k in range(6):
        vec=[(100000+(k+1)**(j+1)%23, ((k+2)**(j+3)+j)%31-15) for j in range(3)]+[(0,0)]*6
        vec[3+k]=(50000000,0)
        size=dot(vec,list(map(conj,vec)))[0]
        for i,row in enumerate(rows):
            numerator=dot(row,vec)
            products=[mul(numerator,conj(z)) for z in vec]
            rows[i]=[(size*a-2*c,size*b-2*d) for (a,b),(c,d) in zip(row,products)]
        denom*=size
    for i in range(3):
        for j in range(3):
            assert dot(rows[i],list(map(conj,rows[j])))==(denom**2*(i==j),0)
    p=[];weights=[]
    for col in zip(*rows):
        pr,norm=project(col)
        p.append(pr);weights.append(F(norm,denom**2))
    assert min(weights)>0 and tuple(sum(w*z for w,z in zip(weights,col)) for col in zip(*p))==I
    # A nonzero modular determinant certifies real independence of all nine Hermitian projectors.
    prime=1009
    m=[[z.numerator*pow(z.denominator,-1,prime)%prime for z in row] for row in p]
    determinant=1
    for i in range(9):
        j=next(j for j in range(i,9) if m[j][i])
        if j!=i:
            m[i],m[j]=m[j],m[i];determinant=-determinant
        pivot=m[i][i];determinant=determinant*pivot%prime
        for j in range(i+1,9):
            q=m[j][i]*pow(pivot,-1,prime)%prime
            m[j]=[(a-q*b)%prime for a,b in zip(m[j],m[i])]
    assert determinant%prime
    return p,determinant%prime

def positive(a):
    x,y,z,r,s,t,u,v,w=a
    m2=x*y-r*r-s*s
    m3=m2*z-x*(v*v+w*w)-y*(t*t+u*u)+2*((r*v-s*w)*t+(s*v+r*w)*u)
    return min(x,m2,m3)>0

def certificate(slots):
    kinds=sorted({min(i,3) for i in slots})
    if len(kinds)<3:
        base=tuple(map(sum,zip(*(CENTERS[i] for i in kinds))))
    else:
        assert kinds[-1]==3
        a,b=kinds[:2]
        # Permute the rational majorant for the two coordinate rays and the flat ray.
        diag=[45527]*3;diag[a]=diag[b]=105839
        upper=[10975 if {i,j}=={a,b} else 15861 for i,j in ((0,1),(0,2),(1,2))]
        base=tuple(F(x,100000) for x in diag+[t for x in upper for t in (x,0)])
    return tuple(z+F(t,1000) for z,t in zip(base,I))

def verify():
    ps,det=contact()
    omitted=(0,1,2)
    checked=0
    max_trace=0
    for slots in combinations_with_replacement(range(9),3):
        if slots==omitted:continue
        z=certificate(slots)
        for j in slots:assert positive(tuple(a-b for a,b in zip(z,ps[j]))),slots
        trace=sum(z[:3])
        assert trace<1+2*F(79,100)
        max_trace=max(max_trace,trace);checked+=1
    assert checked==164
    fidelities=sum(ps[i][i] for i in range(3))
    assert fidelities>1+2*F(999,1000)
    epsilon=F(1,1000)
    low=F(79,100)
    assert 1+2*low-max_trace > (3+2*(1-low))*epsilon
    assert (1+epsilon)*(3-fidelities) < (1-F(999,1000))*(2-2*epsilon)
    # t_H is the unique root of this polynomial for v>1/2.
    def poly(v):
        x=1+2*v
        return 9*x**3-36*x**2+36*x-8
    assert poly(F(79,100))<0<poly(F(999,1000))
    print(f'Rank-nine contact determinant mod 1009 = {det}; all weights strictly positive.')
    print(f'{checked} strict multiset upper certificates already at 79/100; largest ceiling {max_trace}.')
    print('The coordinate basis with labels (0,1,2) passes at 999/1000; exactly one multiset survives at Hesse.')
    print('The same result holds under independent cost perturbations <= 1/1000 on all nine kernel complements.')
if __name__=='__main__':verify()
