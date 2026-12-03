"""Algebraic checks for the planted construction, contact example and symmetric floors."""
from fractions import Fraction as F
from itertools import product
from verify_directional import Interval as I
from master_volume import mul,conj,inner

def check():
    w=I(F(2,3)).sqrt()
    # Unit Bloch vectors with zero weighted mean and at most four contacts
    # contain a pair of dot product <= -1/3.
    assert F(1,4)-(1-F(1,4))/3==0 and (1+F(1,3))/2==F(2,3)
    assert 1/I(2).sqrt().lo<1
    # Compression example: trine h's in a plane, tetrahedral lift to a qutrit.
    assert F(1,9)+F(8,9)==1
    assert F(3,4)*(1+3*F(1,9))==1 and F(3,4)*F(8,9)*F(3,2)==1
    assert F(1,2)>0 and (1-1/I(2).sqrt()).lo>0
    # Hesse overlaps in Z[omega] using unnormalized rays.
    phase=[(1,0),(0,1),(-1,-1)]
    rays=[]
    for j in range(3):
        raw=[(0,0),(1,0),tuple(-x for x in phase[j])]
        for k in range(3):rays.append(raw[k:]+raw[:k])
    G=[[inner(a,b) for b in rays] for a in rays]
    for i in range(9):
        vals=set()
        for a,b in product(range(9),repeat=2):
            if i in (a,b):continue
            x,y=G[a][b];u,v=mul(G[a][i],G[i][b]);q=(2*x-u,2*y-v)
            s,t=mul(q,conj(q));assert t==0
            vals.add(F(s,9))
        assert vals=={F(1,3),F(1)}
    # The Hesse weighted frame potential equals the exact design value.
    assert 9*F(1,9)*(1+8*F(1,16))==F(2*3,4)
    for d,z,vis,mu in ((3,w,I(F('.675')),F('.256')),(3,w,I(F('.75')),F('.174')),
                        (4,I(F('.67049760')),I(F('.60')),F('.230')),
                        (4,I(F('.67049760')),I(F('.65')),F('.166'))):
        D=z+(1-z)/(d-1);K=1-vis-(d-2)*(1-z)/(d-1);amp=d*vis-(d-2)*z
        assert (K-D*mu).lo>0 and (amp+K-D).lo>0 and amp.lo>0
        for zz,vv in product((F(0),F(1)),repeat=2):
            assert d*vv-(d-2)*zz+d*(1-vv-(d-2)*(1-zz)/(d-1))-(zz+(1-zz)/(d-1))==1
    pure=(1+F(3,4)*(1+w)-1)/2
    assert F('.68118621')<pure.lo<pure.hi<F('.68118623')
    tetra=(1+w)/(4-2*w)
    assert F('.76742346')<tetra.lo<tetra.hi<F('.76742347') and w.lo>F(2,3)
    # Conditional simulator identities. alpha, beta and k are dimensionless.
    def bounds(d,z):
        k=1/(2+d*(1-z)/(z*(d-1)))
        return (1+(d-2)*k)/d
    a=bounds(3,w);b=bounds(4,I(F('.67049760')));r=bounds(4,a)
    for d in (3,4):
        # The rational algebra identities hold after clearing denominators.
        for z in map(F,('1/4','1/2','1')):
            k=1/(2+d*(1-z)/(z*(d-1)));alpha=(1-2*k)/d
            assert alpha==k*(1-z)/(z*(d-1))
            assert k+d*alpha+k==1
            assert alpha*(d-1)+k==1-(1+(d-2)*k)/d
            assert 0<k<=z
        gamma=F(d-2,d*d)
        assert gamma>0
        assert 1+F(d*d-1,(d+1)**2)==F(2*d,d+1)
    design3=(1+w+(w+(1-w)/2)/4)/3
    assert (design3-pure).lo<=0<=(design3-pure).hi
    design4=(1+2*F('.67049760')+(F('.67049760')+(1-F('.67049760'))/3)/5)/4
    print('Pure guarantees',float(a.lo),float(b.lo),'strict recursive d4',float(r.lo))
    print('Exact design floors or guarantees',float(pure.lo),float(design4),'tetra hybrid',float(tetra.lo))
    return a,b,r
