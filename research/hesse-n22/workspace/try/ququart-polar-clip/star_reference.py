"""Exact rational Gram and shared-trace checks. Run without -O from any directory."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb,prod
# Bernstein change-of-basis routines used in the prior Gram certificates.
def binverse(n):
    tab=[[F(comb(n,j))*F(i,n)**j*(1-F(i,n))**(n-j) for j in range(n+1)]
         +[F(i==j) for j in range(n+1)] for i in range(n+1)]
    for i in range(n+1):
        v=tab[i][i]
        tab[i]=[x/v for x in tab[i]]
        for j in range(n+1):
            if j!=i:
                k=tab[j][i]
                tab[j]=[a-k*b for a,b in zip(tab[j],tab[i])]
    return [row[n+1:] for row in tab]

def lines(dims,axis):
    # Lexicographic flattened tensor, last axis fastest.
    stride=prod(dims[axis+1:])
    for block in range(0,prod(dims),stride*dims[axis]):
        for k in range(stride):
            yield [block+k+i*stride for i in range(dims[axis])]

def positive_polynomial(evaluate,degree,left,right):
    # Interpolate Bernstein coefficients exactly and subdivide as needed.
    def check(l,r,depth):
        M=[]
        for j in range(degree+1):
            z=F(j,degree)
            M.append([comb(degree,i)*z**i*(1-z)**(degree-i) for i in range(degree+1)]+[evaluate(l+(r-l)*z)])
        for i in range(degree+1):
            k=next(k for k in range(i,degree+1) if M[k][i])
            M[k],M[i]=M[i],M[k];M[i]=[v/M[i][i] for v in M[i]]
            for k in range(degree+1):
                if k!=i:
                    v=M[k][i];M[k]=[a-v*b for a,b in zip(M[k],M[i])]
        if all(row[-1]>0 for row in M):return
        assert depth<24
        mid=(l+r)/2
        check(l,mid,depth+1);check(mid,r,depth+1)
    check(F(left),F(right),0)

# Integer proposal rows at scale 10^8. The first ten are additionally
# contracted toward the uniform three-effect measurement.
STAR = [-39484007,65411504,191165285,104584802,-71461703,-33399296,
        1844476,15505843,7471360,50764902,1272884,7811038,662748,4296423]

QUQUART = [-30935636,50435606,157816322,83390998,-64966840,-27151245,
           1102754,26037970,23658805,70214693,2291325,15608491,1575591,2269000,58258998]

def parameters(row):
    return [F(x,10**8)*(F(4999,5000) if j<10 else 1)
            for j,x in enumerate(row)]

def minors(par,t,r,s,w,ambient=3):
    a,b,c,e,f,g,L,H,J,K=par[:10]
    p=[r,(1-r)*s,(1-r)*(1-s)]
    T=[1+t,1-t,0];V=[x*x-x for x in T]
    dot=sum(x*y for x,y in zip(T,p))
    h=F(1,3)+a*(dot+t*t-F(3,ambient))+b*(sum(x*y for x,y in zip(V,p))/2-F(1,ambient**2))
    G=dot/2-F(1,ambient)
    fx=G*G-(1-t*t)*p[0]*p[1]*w
    av=G*(t*t-F(1,ambient))
    h+=H*(fx+2*av)
    xx=J*fx+2*K*av
    yy=-J*av/2-K*fx
    scalar=(xx+2*yy)/3
    diag=[]
    for i,(y,l,z) in enumerate(zip(p,T,V)):
        diag.append(h+xx*y+yy*l-scalar+L*(dot*y-t*t*l-(dot-2*t*t)/3)+(c*(2*y-l)+e*(2*z-2*y*l-(4*t*t-2*dot)/3)
                     +f*(2*t*t*y-dot*l/2-(2*t*t-dot)/3)
                     +g*(l*l*y-((1-t*t)*p[1-i] if i<2 else 0)-2*z*y))/3)
    off=[]
    for i,j in combinations(range(3),2):
        ex=1-t*t if (i,j)==(0,1) else F(0)
        aa=xx+L*dot+(2*c-e*(T[i]+T[j])+f*(2*t*t+ex/2)+g*(T[i]*T[j]-V[i]-V[j]))/3
        bb=ex*(f/2-g)/3
        if (i,j)==(0,1):
            tail=J*(t*t-F(1,ambient))*ex/4
            aa-=tail;bb-=tail
        off.append((aa,bb))
    ar,br=off[0]; off01=ar+br*(2*w-1)
    # Factors of sqrt(p_i p_j) are removed from each off-diagonal.
    sq01=off01**2+4*br**2*w*(1-w)
    o02,o12=off[1][0],off[2][0]
    d0,d1,d2=diag
    m2=d0*d1-sq01*p[0]*p[1]
    det=m2*d2-d0*o12**2*p[1]*p[2]-d1*o02**2*p[0]*p[2]+2*off01*o02*o12*p[0]*p[1]*p[2]
    spare = h-scalar-L*(dot-2*t*t)/3-(2*e+f)*(2*t*t-dot)/9
    if ambient==4:
        spare -= par[-1]*(1-t*t)*p[2]
    return d0,m2,det,diag,off,h,spare

def certify_box(par,order,stars,ambient=3):
    n=max(order,1)
    component=order-1 if order else 6
    deg=(4*n,3*n,3*n,n) if stars else (3*n,2*n,2*n,1)
    dims=tuple(k+1 for k in deg)
    index=list(product(*(range(n) for n in dims)))
    net=[minors(par,*(F(x,k) for x,k in zip(ix,deg)),ambient=ambient)[component] for ix in index]
    for axis,n in enumerate(deg):
        inv=binverse(n)
        for ix in lines(dims,axis):
            vals=[net[i] for i in ix]
            for i,row in zip(ix,inv):net[i]=sum(x*y for x,y in zip(row,vals))
    point=(F(3,11),F(4,17),F(5,19),F(2,7))
    bez=[[comb(n,i)*z**i*(1-z)**(n-i) for i in range(n+1)] for z,n in zip(point,deg)]
    assert minors(par,*point,ambient=ambient)[component]==sum(v*prod(q[j] for q,j in zip(bez,ix)) for v,ix in zip(net,index))
    scaled=[int(v*10**42//1) for v in net]
    paths=[list(lines(dims,j)) for j in range(len(deg))]
    seen=0
    # For the seven-coefficient model the last axis is affine: both endpoints suffice.
    stack=[(scaled,0)]
    while stack:
        arr,depth=stack.pop()
        if min(arr)>0:
            seen+=1;continue
        assert depth<63 and max(arr)>0,(order,depth,min(arr),max(arr))
        aa=[0]*len(net);bb=aa.copy()
        for ix in paths[depth%(4 if stars else 3)]:
            vals=[arr[j] for j in ix]
            for i,j in zip(ix,reversed(ix)):
                aa[i],bb[j]=vals[0],vals[-1]
                vals=[(x+y)//2 for x,y in zip(vals,vals[1:])]
        stack.extend([(aa,depth+1),(bb,depth+1)])
    return seen

def check(par,v,stars,ambient=3):
    a,b,c,e,f,g,L,H,J,K,m,j,u,tilt=par[:14]
    assert min(m,m+j,u)>=0
    R=ambient/(1-v)-(ambient-1)
    raw=2*c/ambient+(-4*e+2*f+6*L)/ambient**2
    if ambient==4:
        assert par[-1]>=0
        raw+=3*par[-1]/32
    same=F(1,3)+(3-F(3,ambient))*a+(1-F(1,ambient**2))*b+3*H*(1-F(1,ambient))**2
    A=3*(same-m-j-u);B=3*(m+j/ambient)
    for s in (1,R):
        positive_polynomial(lambda p:s*((raw-v+3*v*u/ambient**2)*p+v*(A*p**3+B*p**2))-tilt*(p-F(1,ambient**2)),3,0,F(1,ambient))
    def split(x,sg):
        _,_,_,di,off,base,_=minors(par,F(1),x,F(0),F(1),ambient)
        arr=([d-u for d in di] if sg==1 else [3*base-d-m-j*x for d in di])
        # Here only the 0,2 off-diagonal can survive.
        return arr[1],arr[0],arr[0]*arr[2]-x*(1-x)*off[1][0]**2
    # Degree <=6 in x; positivity of scalar singleton and its residual binary complement.
    for sg,k in product((1,-1),range(3)):
        positive_polynomial(lambda x:split(x,sg)[k],6,0,1)
    leaves=[]
    for n in ((1,2,3,0) if ambient==4 else (1,2,3)):
        leaves.append(certify_box(par,n,stars,ambient));print('minor',n,'leaves',leaves[-1],flush=True)
    print('Unrestricted visibility in dimension',ambient,'>=',v,'raw',raw,'Bernstein leaves',leaves,flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check(parameters(STAR),F(2703,4000),True)
    check(parameters(QUQUART),F(5669,10000),True,4)
