"""Replay with python3 -IS verify_compressed.pyz from any directory."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys
import zipfile

from ranked import verify
from verify_directional import Interval as I
from verify_dual_polar import certify_weights
from verify_repair import universal


def identities():
    # Polynomial identities after clearing denominators. The grids exceed
    # the degrees in each variable separately.
    for d in (2, 3, 4, 5):
        for w in map(F, range(4)):
            for r in map(F, range(4)):
                assert 1-w*r-(1-w)*(d-2+r)/(d-1) == (1+(d-2)*w)*(1-r)/(d-1)
    for a in map(F, range(4)):
        for b in map(F, range(4)):
            for x in map(F, range(4)):
                assert (a-b)**2+4*a*b*(1-x)==(1-x)*(a+b)**2+x*(a-b)**2
    for e in map(F, ('0','1/7','1/2','1')):
        # Squared components of the two rare-ray companions.
        p=(1-e)/(2-e)
        assert e+(2-e)*p==1 and (2-e)*(1-p)==1
        assert (2-e)*p*(1-p)==(1-e)/(2-e)
    # Cauchy remainder proving the two-input harmonic-mean majorant.
    for x,y,X,Y in ((F(x),F(y),F(X),F(Y)) for x in range(4) for y in range(4)
                     for X in range(4) for Y in range(4)):
        assert (x+y)*(Y*Y*x+X*X*y)-x*y*(X+Y)**2==(x*Y-y*X)**2


def conditional(d,v,K,pairs):
    t=(1-v)/d
    R=1/t-(d-1)
    rt=I(R).sqrt()
    m=4*rt/(d*(1+rt)*(1+rt))
    cap=v*(1-m)
    if pairs:
        cap=cap*(I(d-1)/(d-m)).sqrt()
    assert (K*(1-cap)).lo>v
    return v


def diagnostic():
    w=I(F(2,3)).sqrt()
    # qutrit flagged tetrahedron, unit in-plane useful cost.
    v=F(77,100); t=(1-v)/3
    b=F(1,16); y=2*t/(1-2*t); z=y-b
    plane=(2*t*(1+b)-(1-w), t*(1+b)+(2*t-1)*z, 2*(2*t-1)*z)
    for i,p in enumerate(plane):
        for j,l in enumerate((t*(1+b)-b,2*t*z)):
            score=I(0)+p+l
            if (i,j)==(1,0):assert score.lo==score.hi==0
            else:assert score.hi<0
    assert 1/(3*(1+y))==(1-2*t)/3
    # d4 opposite-block binary eigenvalues; reassigning a weighted polar
    # cannot lower the per-plane cost below min(b, a(1-w)).
    a=F(74,100);b=(1-a)/2
    assert b>0 and (a*(1-w)).lo>b and b+abs(a-b)==a
    assert (a*w).hi<a
    print('Conditional rho suprema on the two benchmark frames:',(1-2*t)/3,a/3)


def main():
    if not __debug__:raise RuntimeError('assertions required')
    universal()
    with zipfile.ZipFile(sys.argv[0]) as z:
        values=json.loads(z.read('ranked_constants.json'))
        frame=json.loads(z.read('tetra_contact.json'))
    rays=frame['bloch_vectors_times_sqrt3']
    assert frame['planes']==[[0,1],[2,3]] and F(frame['ray_weight'])==F(1,2)
    assert len(rays)==4 and all(sum(row[k] for row in rays)==0 for k in range(3))
    for i,u in enumerate(rays):
        for j,y in enumerate(rays):
            assert sum(a*b for a,b in zip(u,y))==(3 if i==j else -1)
    vis={}
    for d in (3,4):
        v,q,e,*L=map(F,values[str(d)])
        assert len(L)==d*d
        leaves=verify(d,v,q,e,L)
        old=F('.67049760' if d==3 else '.56097364')
        print('Unrestricted',d,v,'gain',v-old,'Bernstein leaves',leaves)
        vis[d]=v
    from moments import check as moments
    moments()
    identities()
    from tetra import check as tetrahedron
    tetrahedron()
    diagnostic()
    for d in (3,4):
        w=I(F(2,3)).sqrt() if d==3 else I(vis[3])
        K=(1+(d-2)*w)/(d-1)
        u,a,b,target,alone,pair=({
            3:('.757','.715','-.056','.75','.551606','.582609'),
            4:('.723','.765','-.021','.65','.484065','.504557')
        })[d]
        u,a,b,target,alone,pair=map(F,(u,a,b,target,alone,pair))
        certify_weights(d,u,a,b)
        print('Dimension',d,'fixed-pivot-mixture infimum',float(K.lo/2),
              'all-complement contact guarantee',conditional(d,alone,K,False),
              'with binary projectors',conditional(d,pair,K,True))
        print('Sufficient conditions on rho or beta:',float((1-target/K).lo),
              (1-target)/(1-u)-1)
        if d==3:assert (K*(1-F('.175'))).hi<F('.75')


if __name__=='__main__': main()
