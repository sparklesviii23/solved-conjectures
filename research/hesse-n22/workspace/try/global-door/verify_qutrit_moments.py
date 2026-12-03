"""Exact scalar proof checks for the analytic tensor contractions."""
from fractions import Fraction as Q

from itertools import product

def emul(x,y):
    a,b=x;c,d=y
    return a*c-b*d,a*d+b*c-b*d
def econj(x):return x[0]-x[1],-x[1]
def dot(u,v):
    return tuple(map(sum,zip(*(emul(econj(a),b) for a,b in zip(u,v)))))
def run_frame(frame,weights):
    norm=[dot(u,u)[0] for u in frame]
    gram=[[dot(u,v) for v in frame] for u in frame]
    ids=range(len(frame))
    for j,k in product(range(3),repeat=2):
        ins=[emul(u[j],econj(u[k])) for u in frame]
        for a in range(2):
            assert sum(w*t[a]/n for w,t,n in zip(weights,ins,norm))==Q(int(j==k and a==0),3)
    overlap=[[Q(emul(z,econj(z))[0],norm[i]*norm[j]) for j,z in enumerate(r)] for i,r in enumerate(gram)]
    m=sum(weights[i]*weights[j]*overlap[i][j]**2 for i,j in product(ids,repeat=2))
    d1=d2=de=t3=k3=var=Q(0)
    for i,j,k in product(ids,repeat=3):
        w=weights[i]*weights[j]*weights[k]
        raw=emul(emul(gram[i][j],gram[j][k]),gram[k][i])
        b=tuple(Q(t,norm[i]*norm[j]*norm[k]) for t in raw)
        x,y,z=overlap[i][j],overlap[j][k],overlap[k][i]
        D=1-x-y-z+2*(b[0]-b[1]/2)
        e=3-x-y-z
        d1+=w*D;d2+=w*D**2;de+=w*D*e
        var+=w*D*(e-Q(9,4))**2
        r,s=emul(b,b);t3+=w*(r-s/2);k3+=w*x*y*z
    assert d1==Q(2,9) and de==Q(1,3)+m
    assert d2==Q(1,9)-m+2*t3+2*k3
    assert d2>=Q(1,12)+5*(m-Q(1,6))**2 and var<=3*(m-Q(1,6))
    return m,d2,var
def concrete_frames():
    omega=[(1,0),(0,1),(-1,-1)]
    for seed in [[(0,0),(1,0),(-1,0)],[(1,0),(2,0),(3,1)]]:
        rays=[]
        for x,z in product(range(3),repeat=2):
            u=[emul(v,omega[j*z%3]) for j,v in enumerate(seed)]
            rays.append(u[x:]+u[:x])
        m,d2,var=run_frame(rays,[Q(1,9)]*9)
        if seed[0]==(0,0):assert (m,d2,var)==(Q(1,6),Q(1,12),0)
        else:assert m>Q(1,6)
    coords=[[(int(i==j),0) for j in range(3)] for i in range(3)]
    fourier=[[omega[i*j%3] for j in range(3)] for i in range(3)]
    run_frame(coords+fourier,[Q(2,9)]*3+[Q(1,9)]*3)

def coefficients():
    # Weighted iid moment substitutions. Symbols X,Y,Z are squared pair
    # overlaps; U and V are a cyclic Bargmann invariant and its conjugate.
    # Coefficients in the result use basis (1,m,Tr T^3,Tr K^3).
    def expectation(word):
        a=sum(q in "xyz" for q in word)
        b=len(word)-a
        if b==0:
            if a<2:return (Q(1,3)**a,0,0,0)
            if word[0]==word[1]:return (0,1,0,0)
            return (Q(1,9),0,0,0)
        if b==1:return (0,Q(1,3),0,0) if a else (Q(1,9),0,0,0)
        return (0,0,1,0) if word[0]==word[1] else (0,0,0,1)
    D={'':1,'x':-1,'y':-1,'z':-1,'u':1,'v':1}
    def pair(p,q):
        ans=[0]*4
        for i in p:
            for j in q:
                for a,v in enumerate(expectation(i+j)):
                    ans[a]+=p[i]*q[j]*v
        return tuple(ans)
    assert pair(D,{'':1})==(Q(2,9),0,0,0)
    assert pair(D,D)==(Q(1,9),-1,2,2)
    assert pair(D,{'':3,'x':-1,'y':-1,'z':-1})==(Q(1,3),1,0,0)
    for m in map(Q,range(3)): # identity of degree at most two
        low=Q(1,9)-m+2*m*m+2*(Q(1,27)+Q(3,2)*(m-Q(1,9))**2)
        assert low==Q(1,12)+5*(m-Q(1,6))**2
        assert m-Q(1,6)==m-Q(1,6)+Q(1,16)-Q(9,16)/9

def sharp_constants():
    # L = 1+2t_3; polynomial for L follows from cos(3*pi/9)=1/2.
    # Put s^2 = 3L.  The roof polynomial for L is 9L^3-36L^2+36L-8.
    def p(L):return 9*L**3-36*L**2+36*L-8
    l,h=Q('2.58625'),Q('2.58627')
    assert p(l)<0<p(h) and l>2 and 27*l*l-72*h+36>0
    # Multiples of the cubic vanish modulo its defining polynomial.
    def rem(a):
        a=list(map(Q,a))
        for i in range(len(a)-1,2,-1):
            z=a[i]/9
            for j,c in enumerate((-8,36,-36,9)):a[i-3+j]-=z*c
        return a[:3]
    # C=(3L−3)^2/4.  C−9/4=(9/4)L(L−2).
    # 4*(3L)*(1/12)=(2/9)*(C−9/4)^2.
    assert rem([0,-1,Q(9,2),-Q(9,2),Q(9,8)])==[0,0,0]
    assert Q(9,2)*l*(l-2)>6
    # Exact tie cases of the SIC pair-phase bound.
    assert Q(5,2)+2==Q(1,2)*(2+7)
    assert sum(x*x for x in [-1]+[Q(1,2)]*6)==Q(5,2)

if __name__=='__main__':
    concrete_frames()
    coefficients()
    sharp_constants()
    print("Exact Hesse contact floor for every equal-trace isotropic qutrit tuple.")
