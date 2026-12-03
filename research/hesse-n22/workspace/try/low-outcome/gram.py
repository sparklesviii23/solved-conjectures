"""Exact Bernstein certificates for the Gram-weighted ternary simulator."""
from fractions import Fraction as Q
from math import comb, prod
from itertools import combinations, product as cartesian
if not __debug__:
    raise RuntimeError("Run without -O")
def bernstein_positive(coeff,lo,hi,depth=0):
    n=len(coeff)-1
    shifted=[sum(coeff[k]*comb(k,i)*lo**(k-i)*(hi-lo)**i for k in range(i,n+1)) for i in range(n+1)]
    controls=[sum(shifted[k]*Q(comb(i,k),comb(n,k)) for k in range(i+1)) for i in range(n+1)]
    if min(controls)>=0:return
    assert depth<20
    mid=(lo+hi)/2
    bernstein_positive(coeff,lo,mid,depth+1)
    bernstein_positive(coeff,mid,hi,depth+1)
def triple_minors(t,r,s,sign,test=None):
    a,b,c,e,f,g,L=params
    p=[r,(1-r)*s,(1-r)*(1-s)]
    T=[1+t,1-t,0]
    V=[x*x-x for x in T]
    dot=sum(x*y for x,y in zip(T,p))
    h0=Q(1,3)+a*(dot+t*t-Q(3,ambient))+b*(sum(x*y for x,y in zip(V,p))/2-Q(1,ambient**2))
    diag=[]
    off=[]
    for i,(y,l,z) in enumerate(zip(p,T,V)):
        diag.append(h0+L*(dot*y-t*t*l-(dot-2*t*t)/3)+(c*(2*y-l)+e*(2*z-2*y*l-(4*t*t-2*dot)/3)
                     +f*(2*t*t*y-dot*l/2-(2*t*t-dot)/3)
                     +g*(l*l*y-((1-t*t)*p[1-i] if i<2 else 0)-2*z*y))/3)
    for i,j in combinations(range(3),2):
        extra=1-t*t if (i,j)==(0,1) else Q(0)
        off.append(L*dot+(2*c-e*(T[i]+T[j])+f*(2*t*t+extra*(1+sign)/2)
                    +g*(T[i]*T[j]-V[i]-V[j]-sign*extra))/3)
    if test is not None:
        ray,y=test
        den=sum(x*x for x in ray)
        nrm=sum(x*x for x in y)
        return (sum(w*w*a for w,a in zip(y,diag))+
                2*sum(y[i]*y[j]*ray[i]*ray[j]*a/den for (i,j),a in zip(combinations(range(3),2),off)))/nrm
    # Entry ij is off_ij times sqrt(p_i p_j) after diagonal rephasing.
    d0,d1,d2=diag
    a01,a02,a12=off
    minor2=d0*d1-a01*a01*p[0]*p[1]
    det=(minor2*d2-d0*a12*a12*p[1]*p[2]-d1*a02*a02*p[0]*p[2]
         +2*a01*a02*a12*p[0]*p[1]*p[2])
    assert all(isinstance(z,Q) for z in [d0,minor2,det])
    return d0,minor2,det,h0-L*(dot-2*t*t)/3-(2*e+f)*(2*t*t-dot)/9

def binverse(n):
    tab=[[Q(comb(n,j))*Q(i,n)**j*(1-Q(i,n))**(n-j) for j in range(n+1)]
         +[Q(i==j) for j in range(n+1)] for i in range(n+1)]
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
def boxcheck(order,sg):
    deg=(2*order,2*order,2*order)
    dims=tuple(k+1 for k in deg)
    net=[triple_minors(*(Q(x,k) for x,k in zip(ix,deg)),sg)[order-1]
         for ix in cartesian(*(range(n) for n in dims))]
    for axis,degree in enumerate(deg):
        inv=binverse(degree)
        for ix in lines(dims,axis):
            vals=[net[i] for i in ix]
            for i,row in zip(ix,inv):net[i]=sum(x*y for x,y in zip(row,vals))
    net=[int(x*10**45//1) for x in net]
    paths=[list(lines(dims,j)) for j in range(3)]
    count=0
    stack=[(net,0)]
    while stack:
        block,depth=stack.pop()
        if min(block)>0:
            count+=1
            continue
        assert depth<60 and max(block)>0
        a,b=[0]*len(net),[0]*len(net)
        for ix in paths[depth%3]:
            vals=[block[i] for i in ix]
            for i,j in zip(ix,reversed(ix)):
                a[i],b[j]=vals[0],vals[-1]
                vals=[(v+w)//2 for v,w in zip(vals,vals[1:])]
        stack.extend([(a,depth+1),(b,depth+1)])
    return count

def dual_cap(n,tests):
    global params,ambient
    old=params,ambient
    ambient=n
    cols=[]
    for tt,ray,sg,y in tests:
        norm=sum(a*a for a in ray)
        r=Q(ray[0]**2,norm)
        s=Q(ray[1]**2,norm-ray[0]**2) if r<1 else Q(0)
        vals=[]
        for j in range(7):
            params=[Q(i==j) for i in range(7)]
            vals.append(triple_minors(Q(tt,20),r,s,sg,(ray,y))-Q(1,3))
        cols.append(vals)
    obj=([0,0,Q(2,3),Q(-4,9),Q(2,9),0,Q(2,3)] if n==3 else
         [Q(-9,128),Q(-3,512),Q(1,2),Q(-1,4),Q(1,8),0,Q(3,8)])
    aug=[list(row)+[-Q(c)] for row,c in zip(zip(*cols),obj)]
    for j in range(7):
        k=next(k for k in range(j,7) if aug[k][j])
        aug[k],aug[j]=aug[j],aug[k]
        u=aug[j][j];aug[j]=[a/u for a in aug[j]]
        for k in range(7):
            if k!=j:
                u=aug[k][j];aug[k]=[a-u*b for a,b in zip(aug[k],aug[j])]
    masses=[row[-1] for row in aug]
    assert min(masses)>0
    params,ambient=old
    return sum(masses)/3+(Q(1,32) if n==4 else 0)

TESTS={3: [[3, [0, 1000, 0], 1, [10000, 0, 0]], [19, [0, 0, 1000], 1, [0, 10000, 0]], [20, [816, 509, 272], -1, [9024, -3800, -2031]], [0, [0, 333, 943], 1, [0, -9780, 2088]], [7, [745, 0, 667], -1, [-9172, 0, 3985]], [8, [707, 0, 707], 1, [9266, 0, -3759]], [20, [333, 314, 889], -1, [-9844, 586, 1660]]], 4: [[0, [408, 373, 833], 1, [6858, 6698, -2846]], [0, [408, 430, 805], 1, [-6701, -6755, 3075]], [19, [0, 0, 1000], 1, [0, 10000, 0]], [4, [0, 1000, 0], -1, [10000, 0, 0]], [12, [667, 0, 745], -1, [-9472, 0, 3207]], [13, [707, 0, 707], -1, [-9396, 0, 3423]], [20, [333, 737, 588], 1, [-9924, 965, 770]]]}

def verify():
    global ambient, params
    for ambient,coeff in [(3,[-40946496,70214677,189689399,101126280,-78164657,-36529895,3101932]),
                          (4,[-32327674,54527537,156613169,83124848,-61567614,-28609282,2391429])]:
        params=[Q(x,10**8)*Q(9985 if ambient==3 else 9994,10000) for x in coeff]
        leaves=[[boxcheck(j,sg) for j in (1,2,3)] for sg in (-1,1)]
        a,b,c,e,f,g,L=params
        v=2*c/ambient-4*e/ambient**2+2*f/ambient**2+6*L/ambient**2
        if ambient==4:
            k=Q(1,3)-3*a/4-b/16
            for r,s in [(Q(1),Q(0)),(Q(0),Q(1)),(Q(0),Q(0))]:
                vals=[triple_minors(t,r,s,1)[3]-k*(1-t*t)*(1-r)*(1-s) for t in (Q(0),Q(1,2),Q(1))]
                if r==s==0:
                    assert vals[0]==0 and vals[2]>0 and 4*vals[1]==vals[2]
                else:
                    c2=2*(vals[0]-2*vals[1]+vals[2])
                    bernstein_positive([vals[0],vals[2]-vals[0]-c2,c2],Q(0),Q(1))
            assert k>0
            v+=3*k/32
        assert v>({3:Q(660,1000),4:Q(557,1000)}[ambient])
        assert Q(1,3)+a*(3-Q(3,ambient))+b*(1-Q(1,ambient**2))>Q(1,10)
        cap=dual_cap(ambient,TESTS[ambient])
        assert v<cap<({3:Q(67,100),4:Q(56,100)}[ambient])
        print("Seven-coefficient ceiling below",Q(cap*10**6//1+1,10**6))
        print("Dimension",ambient,"universal visibility",v,"Bernstein leaves",leaves)
if __name__=="__main__":
    verify()
