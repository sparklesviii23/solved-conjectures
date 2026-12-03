"""Exact optimality of the seven-atom virtual measure on its specified finite LP."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

STAR = (
    F("62153811751/93750000000"),
    F("746625729989/2250000000000"),
    tuple(map(F, ('653160896689/1125000000000', '7779058877/11718750000', '29179163/390625000', '0'))),
    tuple(map(F, ('-29398464131/2250000000000', '32900603563/50000000000', '-126886872549/125000000000', '0'))),
    tuple(map(F, ('-35769696642881/900000000000000', '-33143596299731/225000000000000', '127293013539553/300000000000000', '0'))),
    tuple(map(F, ('219614969206519/450000000000000', '8804823588019/112500000000000', '-13766434927247/150000000000000', '0'))),
)

def solve(A,b):
    rows=[[v for v in line]+[rhs] for line,rhs in zip(A,b)]
    for i in range(len(b)):
        k=next(k for k in range(i,len(b)) if rows[k][i])
        rows[i],rows[k]=rows[k],rows[i]
        line=[v/rows[i][i] for v in rows[i]]
        rows[i]=line
        for j in range(len(b)):
            if j!=i:
                a=rows[j][i];rows[j]=[u-a*v for u,v in zip(rows[j],line)]
    return [row[-1] for row in rows]

def verify():
    v=F(143,200);alpha=(1-v)/3;beta=F(18351,200000)
    n=(4,5);w=(F(1801,10000),F(699,12500))
    s=(F(1617,5000),F(9587783,3495000))
    cap=(F(6667,10000),F(1922,10000))
    raw,same,bx,by,U,V=STAR
    data={}
    scale=10**18
    for k in range(24):
        x=F(k,24)
        def val(f):
            return sum(a*x**j for j,a in enumerate(f))
        data[k]=[val(f) for f in (bx,by,U,V)]
    def atom(key):
        i,j,k,Y,Z=key
        x=F(k,24);g=1-x
        y,z=g*F(Y,24),g*F(Z,24)
        if (i==j and Y>Z) or 9*w[i]*w[j]*x>(1-3*w[i])*(1-3*w[j]):return None
        col=[F(0)]*7;col[i+j]=F(1)
        if i==0 and y>cap[j] or j==0 and z>cap[i]:return None
        aa=s[i]*y;bb=s[j]*z
        disc=g*(aa+bb)**2+x*(aa-bb)**2
        kroot=isqrt(disc.numerator*scale**2//disc.denominator)
        dl=F(kroot,scale);dh=dl+F(dl*dl!=disc,scale)
        plo=(aa+bb-dh)/2;phi=(aa+bb-dl)/2
        xpol,ypol,upol,vpol=data[k]
        lower=[F(0)]*6;upper=lower.copy()
        for a,b,p,q in ((i,j,y,z),(j,i,z,y)):
            A,B=s[a]*p,s[b]*q;K=s[a]-alpha*(2*s[a]+s[b])
            if min(2*K*g+B-A,(K+s[b]-s[a])*g+A-B,K*K*g+K*(B-A)-A*B)<0:return None
            if (alpha-F(1,2))*s[b]+B/2> s[0]*(alpha-F(1,2)+cap[a]/2):return None
            mass=(n[b]-int(i==j))*w[b]/(1+int(i==j))
            col[3+a]+=mass*x;col[5+a]+=mass*p
            star=3*n[a]*w[a]*s[a]*mass*(w[b]*upol+w[a]*vpol+(w[b]*ypol-w[a]*xpol)*p)
            gain=max(0,(alpha-beta)*g*(s[a]-s[b])-(1-2*beta)*A+((1-beta)*x-beta)*B)
            plant=3*mass*((alpha-beta)*g*s[b]+(beta-(1-beta)*x)*B+gain)
            for scores,plane in ((lower,phi),(upper,plo)):
                scores[0]+=star;scores[1+a]+=3*mass*(alpha*g*s[b]-plane)/2
                scores[3+a]+=plant;scores[5]-=3*n[a]*w[a]*mass*plane/2
        return col,lower,upper
    chosen=((0,0,0,16,16),(0,0,8,21,21),(0,0,11,23,23),(0,1,0,0,19),
            (0,1,6,0,2),(0,1,11,0,19),(1,1,15,24,24))
    mix=lambda row:(192*row[0]+6*row[1]+row[3]+row[5])/200
    B=[atom(key)[0] for key in chosen]
    target=[F(1)]*3+[F(1,3)-wi for wi in w]+[F(1,3)]*2
    mass=solve(list(zip(*B)),target)
    assert min(mass)>0
    base=[raw-v+3*v*same*sum(ni*wi**3*si for ni,wi,si in zip(n,w,s)),
          *[alpha*si+s[0]*(alpha-F(1,2)+c/2) for si,c in zip(s,cap)],
          alpha*s[0],alpha*s[1],2*alpha-v*s[0]/3]
    left=base.copy();right=base.copy()
    dual_hi=[F(0)]*7
    for k,key in enumerate(chosen):
        _,lo,hi=atom(key)
        left=[a+mass[k]*b for a,b in zip(left,lo)]
        right=[a+mass[k]*b for a,b in zip(right,hi)]
        coeff=solve(B,[F(i==k) for i in range(7)])
        for j,c in enumerate(coeff):
            dual_hi[j]+=c*(mix(hi) if c>=0 else mix(lo))
    assert left[1]>right[2] and left[3]>right[4]
    assert mix(right)<-F(254,100000)
    count=0;smallest=None
    for i,j in [(0,0),(0,1),(1,1)]:
        for k,Y,Z in product(range(24),range(25),range(25)):
            key=(i,j,k,Y,Z)
            item=atom(key)
            if item is None:continue
            count+=1
            if key in chosen:continue
            col,lo,_=item
            assert min(col)>=0
            rc=mix(lo)-sum(a*b for a,b in zip(col,dual_hi))
            assert rc>F(2,10**6),(key,rc)
            smallest=rc if smallest is None else min(smallest,rc)
    assert count==10032
    print('Finite LP optimality certified. 10032 admitted atoms; seven in unique optimal support; all other reduced costs > 1/500000.')
    print('Optimal value lies in',F((mix(left)*10**12).__floor__(),10**12),
          F((mix(right)*10**12).__ceil__(),10**12))
def trace_rescue():
    # Exact endpoint, monotonicities, and comparison of the two cost ceilings.
    alpha=F(19,200)
    mass,contact=F(43,20),F(4,25)
    r,kappa=F(41,5),F(101,100)
    low=(1-2*alpha)*kappa-alpha*r
    high=4*r/27
    assert high>low and 3-mass-contact>0
    slope=alpha+mass*alpha/2-2*(3-mass-contact)/27
    assert slope>0 and F(4,27)+alpha>0
    value=alpha*r+2*alpha-F(1,2)-(mass*low+(3-mass-contact)*high)/2
    assert value==F(28283,3600000)>0
    print('Trace-only conditional rescue on the high-ratio class: surplus/m >=',value)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    verify()
    trace_rescue()
