"""Exact arithmetic checks for Directional-operator.md. Python standard library."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import prod
from verify_directional import Interval as I
from verify_mixed import load

def box(a):return a if isinstance(a,I) else I(a)
def sq(a):return a*a
def root(a):return box(a).sqrt()
def maximum(items):return I(max(box(x).lo for x in items),max(box(x).hi for x in items))

def weight(c,d):
    v,l={3:(Q('.757'),Q('.659')),4:(Q('.723'),Q('.744'))}[d]
    eta=Q(1,100000)
    if c==1:return I(eta)
    b=root((1+(d-1)*v)/((d-1)*(1-v)))-1/root((d-1)*(1-c))
    b=I(max(0,b.lo),max(0,b.hi))
    return eta+(1-l*c)*sq(b)

def leak(z1,z2,x):
    return z2*x/(z1+z2+2*root(z1*z2*(1-x)))

def axial(c,d,mode):
    b=(2-c)/3;x=(1-c)/(2-c);y=1-3*x*(1-x)
    u,t=(I(1),I(1)) if mode==0 else (weight(c,d),weight(b,d))
    ec=leak(u,t,x);er=leak(t,u,x);ee=leak(t,t,y)
    pc=c*(1-x)
    assert pc+2*b*(1-y)==1 and 3*b*(1-x)==1
    if mode<2:return maximum([ec,pc*er+(1-pc)*ee])
    def share(a,b):return a/(2*a+b+Q(8,100000))
    ac,ar,aa=share(u,t),share(t,u),share(t,t)
    return maximum([ac,(1-ac)*ec,pc*ar+(1-pc)*aa,
                    pc*(1-ar)*er+(1-pc)*(1-aa)*ee,
                    c*(ac*(1-ec)+ar*ec)+(1-c)*aa,
                    c*(ar*(1-ec)+ac*ec)+(1-c)*aa])

def grid(data):
    cs=list(map(Q,data['axial_grid']))
    for d in (3,4):
        for mode,win,lo in [(0,0,'.14555939749'),(1,2,'.09175170953'),(2,3,{3:'.46959933687',4:'.46868501292'}[d])]:
            results=[axial(c,d,mode) for c in cs];r=results[win]
            assert all(r.lo>z.hi for j,z in enumerate(results) if j!=win)
            assert Q(lo)<r.lo<=r.hi<Q(lo)+Q(1,10**11)
            print('Axial grid',d,('polar','weighted','repaired PGM')[mode],'>',lo,'at c =',cs[win])
    assert Q('.14644660940')<((1-1/root(2))/2).lo

class Jet:
    """Outward intervals for a function and its first two derivatives."""
    def __init__(self,value,first=0,second=0):
        self.v,self.f,self.s=map(box,(value,first,second))
    @staticmethod
    def cast(x):return x if isinstance(x,Jet) else Jet(x)
    def __add__(self,x):
        x=self.cast(x);return Jet(self.v+x.v,self.f+x.f,self.s+x.s)
    __radd__=__add__
    def __neg__(self):return Jet(-self.v,-self.f,-self.s)
    def __sub__(self,x):return self+-self.cast(x)
    def __rsub__(self,x):return self.cast(x)+-self
    def __mul__(self,x):
        x=self.cast(x)
        return Jet(self.v*x.v,self.f*x.v+self.v*x.f,self.s*x.v+2*self.f*x.f+self.v*x.s)
    __rmul__=__mul__
    def inverse(self):
        y=1/self.v
        return Jet(y,-y*y*self.f,2*y*y*y*self.f*self.f-y*y*self.s)
    def __truediv__(self,x):return self*self.cast(x).inverse()
    def __rtruediv__(self,x):return self.cast(x)*self.inverse()
    def sqrt(self):
        y=root(self.v);f=self.f/(2*y)
        return Jet(y,f,(self.s-2*f*f)/(2*y))

def central_derivative(L,U,d):
    c=Jet(I(L,U),1);b=(2-c)/3;x=(1-c)/(2-c)
    v,l={3:(Q('.757'),Q('.659')),4:(Q('.723'),Q('.744'))}[d]
    T=Jet(root((1+(d-1)*v)/((d-1)*(1-v))))
    def z(a):
        p=T-1/((d-1)*(1-a)).sqrt()
        assert p.v.lo>0
        return Q(1,100000)+(1-l*a)*p*p
    ratio=z(c)/z(b)
    return x/(1+ratio+2*(ratio*(1-x)).sqrt())

def continuous_axial():
    from functools import lru_cache
    for d,point,lo,hi in [(3,Q('.5911'),Q('.0926944'),Q('.092696')),
                          (4,Q('.5990'),Q('.0930135'),Q('.093015'))]:
        @lru_cache(None)
        def block(c):
            x=(1-c)/(2-c);y=1-3*x*(1-x);b=(2-c)/3
            return x,y,c*(1-x),weight(c,d)/weight(b,d)
        def ell(r,x):
            return x/(1+r+2*root(r*(1-x)))
        assert axial(point,d,1).lo>lo
        left,right=Q('.58'),Q('.61')
        assert central_derivative(left,left,d).f.lo>0 and central_derivative(right,right,d).f.hi<0
        for j in range(128):
            piece=central_derivative(left+(right-left)*j/128,left+(right-left)*(j+1)/128,d)
            assert piece.s.hi<0
        stack=[(Q(0),left),(left,right),(right,Q(1))]
        while stack:
            L,U=stack.pop()
            xl,_,pl,rl=block(L);_,yr,pu,ru=block(U)
            ec=ell(ru,xl).hi;er=ell(1/rl,xl).hi;ee=ell(I(1),yr).hi
            upper=max(ec,pl*er+(1-pl)*ee,pu*er+(1-pu)*ee)
            ring=max(pl*er+(1-pl)*ee,pu*er+(1-pu)*ee)
            if left<=L and U<=right:
                if upper<hi and ring<lo:continue
            elif upper<lo:continue
            assert U-L>Q(1,2**32)
            mid=(L+U)/2
            stack.extend([(L,mid),(mid,U)])
        l,r=left,right
        for _ in range(45):
            mid=(l+r)/2;f=central_derivative(mid,mid,d).f
            if f.lo>0:l=mid
            else:
                assert f.hi<0
                r=mid
        value=central_derivative(l,r,d).v
        floor={3:Q('.09269444500560'),4:Q('.09301360363994')}[d]
        assert floor<value.lo<=value.hi<floor+Q(1,10**14)
        z0,z2,z3=weight(Q(0),d),weight(Q(2,3),d),weight(Q(1,3),d)
        cap=z3/(2*z3+Q(9,100000))
        assert (z0/(2*z0+z2+Q(8,100000))).hi<cap.lo and cap.lo>Q('.49')
        print('Continuous axial weighted-polar supremum lies between',lo,'and',hi)

def split_visibility(d):
    w=root(Q(2,3))
    if d==3:return (1+w)/(4-2*w)
    return 1/(3-2*w)

def irreducible(data):
    for rec in data['irreducible']:
        d,m,c,eps=rec['d'],rec['m'],Q(rec['central']),Q(rec['epsilon'])
        chars=rec['characters']
        assert len(chars)==d and len({(i-j)%m for i in chars for j in chars if i!=j})==m-1
        assert m+d-1==d*d
        s=(2-c+(d-2)*eps)/m
        x=(1-c)/(2-c)
        z1,z2=weight(c,d),weight(s,d)
        # Normalized ray displacement squared <= (d-2)eps/(2-c).
        displacement=root(z2*(d-2)*eps/(2-c))
        # All limiting singular values >= sqrt(eta)*sqrt(1-sqrt(x)).
        stability=2*displacement/root(Q(1,100000)*(1-root(x)))
        conditional_mass=(1-eps)**(d-2)
        exact=leak(z1,z2,x)
        assert root(exact).lo>stability.hi
        lower=conditional_mass*sq(root(exact)-stability)
        target=Q('.70') if d==3 and c<Q(1,2) else Q('.75') if d==3 else Q('.60')
        assert lower.lo>(1-target)/d
        M=(1-c)/(2-c+(d-2)*eps)
        if c>Q('.9'):assert M<Q('.0843')
        total=c+(d-c)/1000
        assert 1-d*c*lower.lo/total<target
        # This entire frame, for ANY cost traces, is covered at the target.
        target=Q('.75') if d==3 else Q('.65')
        R=Q(d)/(1-target)-(d-1)
        v=split_visibility(d)
        assert (v*(1-2*R*(x-M)/(x*x))).lo>target
        print('Irreducible frame',d,'c =',c,'weighted directional error >',lower.lo.__mul__(10**8).__floor__()/10**8,
              'block fallback passes',target)

def rational_moment():
    # A rational Parseval frame: n x 3 orthogonal columns from a Householder.
    n=5;v=[1,2,3,4,5];N=sum(x*x for x in v)
    F=[[Q(i==j)-Q(2*v[i]*v[j],N) for j in range(3)] for i in range(n)]
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    assert all(sum(row[i]*row[j] for row in F)==(i==j) for i in range(3) for j in range(3))
    def det(M):
        return sum((-1)**sum(p[i]>p[j] for i,j in combinations(range(3),2))*prod(row[k] for row,k in zip(M,p)) for p in permutations(range(3)))
    i=1;c=[dot(f,f) for f in F];others=[j for j in range(n) if j!=i]
    # Work with the unnormalized test e and psi=F[i] to keep arithmetic rational.
    e=[F[i][1],-F[i][0],0]
    D={(j,k):dot(F[j],F[k])-dot(F[j],F[i])*dot(F[i],F[k])/c[i] for j in others for k in others}
    g={j:dot(e,F[j])*dot(F[j],F[i])/c[j] for j in others}
    lhs=mass=inv_moment=0
    for j,k in combinations(others,2):
        p=det([F[i],F[j],F[k]])**2/c[i]
        assert p==D[j,j]*D[k,k]-D[j,k]**2
        lhs+=p*(g[j]+g[k])**2;mass+=p
        if p:
            S=[i,j,k]
            inv_moment+=c[j]*c[k]*sum(1-dot(F[a],F[b])**2/(c[a]*c[b]) for a,b in combinations(S,2))
    rhs=sum(D[j,j]*g[j] for j in others)**2+sum(D[j,j]*g[j]**2 for j in others)-sum(D[j,k]**2*g[j]*g[k] for j in others for k in others)
    assert mass==1 and lhs==rhs and inv_moment<=9-4*c[i]
    # Rational matrix iterations reduce on each singular value to the same scalar.
    for t in [Q(1,137),Q(2,3),Q(1)]:
        z=t
        for m in [1,2,4,8,16]:
            assert z==((1+t)**m-(1-t)**m)/((1+t)**m+(1-t)**m)
            assert m*t*(1-z)<=1
            z=2*z/(1+z*z)
    print('Directional Cauchy–Binet moment and polar approximation checks passed.')

def matched_moments(data):
    eps=Q('1e-30')
    for row in data['matched_moments']:
        d,c=row['d'],Q(row['central']);limits=[];moments=[]
        for m,hs in zip(row['sizes'],[row['small'],row['large']]):
            assert len(set(hs))==d and len({(i-j)%m for i in hs for j in hs if i!=j})==m-1
            S=2-c+(d-2)*eps;x=(1-c)/(2-c);b=S/m
            # Each ring label has x_j=(1-c)/S and y_j=1/S.
            M=m*b*(1-c)/S**2
            moments.append((M,M*(1-(1-c)/S)))
            z1,z2=weight(c,d),weight(b,d)
            delta=2*root(z2*(d-2)*eps/(2-c))/root(Q(1,100000)*(1-root(x)))
            a=root(leak(z1,z2,x))
            p=(1-eps)**(d-2)
            assert a.lo>delta.hi
            limits.append(((p*sq(a-delta)).lo,(p*sq(a+delta)+1-p).hi))
        assert moments[0]==moments[1]
        if d==3:assert limits[0][1]<Q('.07858')<Q(1,12)<Q('.10')<Q('.12196')<limits[1][0]
        else:assert limits[0][1]<Q('.09908')<Q('.10')<Q('.11119')<limits[1][0]
        print('Equal directional overlap moments, opposite operator-budget verdicts in d =',d)

def concentrated_pgm():
    for d,c in [(3,Q('.8944')),(4,Q('.9025'))]:
        b=(2-c)/3;x=(1-c)/(2-c);beta=Q(1,8)
        u=weight(c,d);z=weight(b,d)
        h=u*(x+(1-x)/beta)/z
        plane=h/(1+h)
        flag=beta*u/(beta*u+Q(1,100000))
        assert (flag+plane).lo>1
        eig=flag/(flag+plane)
        print('PGM flag eigenvalue, M1 = 0, dimension',d,':',eig.lo.__mul__(10**9).__floor__()/10**9)
        assert eig.lo>{3:Q('.98'),4:Q('.976')}[d]

def direct_filter():
    # Six rays. Normalize T by sqrt(9/2), giving the rational matrix T0/3.
    rays=[]
    for i in range(3):
        for s in (1,-1):
            a=[0]*3;a[(i+1)%3]=1;a[(i+2)%3]=s;rays.append(a)
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    unit=[[Q(i==j) for j in range(3)] for i in range(3)]
    def mm(A,B):return [[dot(row,col) for col in zip(*B)] for row in A]
    def inverse(B):
        M=[row.copy()+r.copy() for row,r in zip(B,unit)]
        for i in range(3):
            k=next(j for j in range(i,3) if M[j][i])
            M[k],M[i]=M[i],M[k];den=M[i][i];M[i]=[t/den for t in M[i]]
            for j in range(3):
                if i==j:continue
                z=M[j][i];M[j]=[a-z*b for a,b in zip(M[j],M[i])]
        return [row[3:] for row in M]
    K=[[Q(0)]*3 for _ in range(3)];err=Q(0);mass=0
    for j,k in combinations(range(1,6),2):
        M=[rays[0],rays[j],rays[k]]
        determinant=sum((-1)**sum(p[a]>p[b] for a,b in combinations(range(3),2))*prod(row[h] for row,h in zip(M,p)) for p in permutations(range(3)))
        prob=Q(determinant**2,32)
        if not prob:continue
        mass+=prob
        Y=[[Q(t,3) for t in col] for col in zip(*M)]
        for _ in range(6):
            G=mm(list(zip(*Y)),Y)
            B=[[unit[i][j]+G[i][j] for j in range(3)] for i in range(3)]
            Y=[[2*t for t in row] for row in mm(Y,inverse(B))]
        G=mm(list(zip(*Y)),Y)
        r=max(sum(abs(unit[i][j]-G[i][j]) for j in range(3)) for i in range(3))
        err+=2*prob*r
        for a in range(3):
            for b in range(3):K[a][b]+=prob*Y[a][0]*Y[b][0]
    assert mass==1 and err<Q(1,10**10)
    # Normalized axes e0, (e1-e2)/sqrt(2). Their cross moment vanishes by symmetry.
    assert K[0][1]==K[0][2]
    hi=max(K[0][0],(K[1][1]+K[2][2]-2*K[1][2])/2)
    assert Q('.06438943012')<hi-err<hi+err<Q('.06438943014')
    print('Direct rational polar filter, six-ray all-cost visibility > .8068317095')

def checks():
    data=load('operator_examples.json')
    rational_moment();grid(data);continuous_axial();irreducible(data);matched_moments(data);concentrated_pgm();direct_filter()
    # The two terms in the exact concentration deficit, expanded after centering.
    for x,y,c in [(Q(2,7),Q(3,7),Q(1,5)),(Q(1,9),Q(2,3),Q(4,5))]:
        t=x+y;u=x/t;r=(1-c)/(2-c)
        defect=t*(u-r)**2+t*u*(1-u)*(1-t)
        assert defect==x*(1-2*r)+t*r*r-x*y
        assert defect>=r*r*t*(1-t)
    w3=Q(74377460209,110940450000);q=2*(1-w3)/(3*(3-w3))
    assert (1-3*q/2)*(1-w3)/3==q and (1-3*q/2)*w3+q/2==1-4*q>Q('.62')
    assert Q(1,8)/(1+Q(1,8))==Q(1,9)
    w=root(Q(2,3));v=split_visibility(4)
    assert Q('.73152523608')<v.lo<=v.hi<Q('.73152523609')
    assert (v*w+(1-v)/2-v).lo<=0<=(v*w+(1-v)/2-v).hi
if __name__=='__main__':checks()
