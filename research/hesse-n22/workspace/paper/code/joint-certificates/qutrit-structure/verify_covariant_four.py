"""Two rational Fourier tilts and one qubit branch cover all rank-two seeds."""
from fractions import Fraction as F

def point(n):
    t=F(n,64)
    return (1-t*t)/(1+t*t),2*t/(1+t*t)

def squared_margin(v,offset,slope,sign,l,r):
    # (offset+slope*k)^2 - v²(1+sign*k)/2.
    a=slope**2
    b=2*offset*slope-sign*v*v/2
    c=offset**2-v*v/2
    assert min(offset+slope*l,offset+slope*r)>0
    checks=[l,r]
    if a>0 and l< -b/(2*a)<r:
        checks.append(-b/(2*a))
    return min(a*k*k+b*k+c for k in checks)

def verify():
    A=F(61,100)
    v=F(79,100)
    assert 2*A*A < F(3,4)  # the planar pair trine passes at sqrt(3)/2
    minima=[]
    for l,r,psi,chi in [(F(0),F(13,20),7,20),(F(13,20),F(1),8,19)]:
        c,s=point(psi)
        u,t=point(chi)
        z=c*c-s*s
        assert z>0 and v*r<=z
        dx=(c*u-A)*v/z
        dy=(s*t-A)*v/z
        minima.extend([squared_margin(v,A,dx,1,l,r),squared_margin(v,A,dy,-1,l,r)])
    assert min(minima)>0
    print('Cyclic ternary ququart POVMs at 79/100; least squared margin',min(minima))

if __name__=='__main__':
    verify()

def rank_mod(rows,prime):
    m=[[x%prime for x in row] for row in rows]
    pivot=0
    for col in range(len(m[0])):
        j=next((j for j in range(pivot,len(m)) if m[j][col]),None)
        if j is None:
            continue
        m[pivot],m[j]=m[j],m[pivot]
        inv=pow(m[pivot][col],-1,prime)
        for j in range(pivot+1,len(m)):
            scale=m[j][col]*inv%prime
            m[j]=[(x-scale*y)%prime for x,y in zip(m[j],m[pivot])]
        pivot+=1
    return pivot

def irreducible_example():
    # Gram rows use the two unit vectors (4,3)/5,(4,-3)/5.
    # Reduce Q(omega) modulo 31 with omega mapped to 5.
    p=31
    assert pow(5,3,p)==1 and 5!=1
    V=[(4,3),(4,-3),(5,0),(0,5)]
    chars=[0,1,2,2]
    supported=[]
    commutators=[]
    for branch in range(3):
        phase=[[pow(5,branch*(a-b),p) for b in chars] for a in chars]
        K=[[phase[i][j]*sum(x*y for x,y in zip(V[i],V[j]))%p
            for j in range(4)] for i in range(4)]
        for a in range(2):
            for b in range(2):
                supported.append([phase[i][j]*V[i][a]*V[j][b] for i in range(4) for j in range(4)])
        for i in range(4):
            for j in range(4):
                commutators.append([(int(a==i)*K[b][j]-int(b==j)*K[i][a])
                                    for a in range(4) for b in range(4)])
    assert rank_mod(supported,p)==12 and rank_mod(commutators,p)==15
    print('Cyclic example with k=7/25 is an irreducible extremal (2,2,2) POVM.')

if __name__=='__main__':
    irreducible_example()
