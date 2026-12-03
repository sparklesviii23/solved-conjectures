"""Check the polar repair results using only exact integers and rational intervals."""
from fractions import Fraction as Q
from itertools import product
from verify_directional import Interval as I
import json
if not __debug__:raise RuntimeError("Run with assertions enabled")
def universal():
    import gram,verify_wall4
    gram.boxcheck=verify_wall4.checked_box
    gram.verify()
    old=verify_wall4.check_ququart()
    for d,w,u,R,M in [(3,Q(74377460209,112500000000),Q('.0004'),Q('7.12'),Q('.013796')),
                        (4,Q(28557092642133,51200000000000),Q('.00012'),Q('6.12'),Q('.005708'))]:
        g=(1-Q(1,d))**2/(d*d-1)
        improved=g+((1-Q(1,d**2))/d**2-g)/R
        v=w/(1-M-3*u*improved)
        baseline=w/(1-M-3*u*g)
        assert improved>g and (R+d-1)*(1-v)>=d
        assert baseline==([old[3],Q(40052023341,71398400000)][d-3])
        from trace_recovery import check
        joint=check(d)
        assert joint>v
        v=joint
        hybrid=(v+baseline)/2
        lam=(v-hybrid)/(d-1+v)
        assert lam>0 and (1-hybrid/v)/d==lam*(1/v+(1-1/v)/d)
        print('Universal d=',d,'v=',v,float(v),'gain',float(v-baseline),'hybrid',hybrid,'polar weight',lam)
    # Strict gap on equal-trace projective input illustrates the determinant normalization.
    for d in (3,4):
        assert 2-6*Q(1,d)>=0

def floor_identities():
    # These polynomial identities have degree at most four in t.
    for t in map(Q,range(5)):
        eps=2*t-t*t
        a=1-t/2;b=-t/2
        assert a*a+b*b+eps/2==1 and 2*a*b+eps/2==0
        # For T=[[r,b],[r,a]], scaled proper polar R=[[a+r,b-r],[r-b,a+r]].
        # R* T is symmetric, with positive determinant and trace for actual t,r.
        for r in map(Q,range(3)):
            assert (a+r)*b+(r-b)*a==(b-r)*r+(a+r)*r
            assert (a+r)*r+(r-b)*r+(b-r)*b+(a+r)*a==(a+r)**2+(r-b)**2
            assert r*(a-b)==r
    # z=1/K <= 1/100: eps/2=z²(1-z²/2)<=z²,
    # m*eps=(2-z²)/z²>=1/z². The certified ceiling tends to zero.
    for d in (3,4):
        z=Q(1,100);assert 1-z*z/2>Q(1,2) and 2-z*z>=1
        assert 4*z+(2+2*d)*z*z<Q('.042')

def algebra():
    from verify_structural import counterexample
    from master_volume import check_outer
    counterexample();check_outer()
    x=1/I(3).sqrt();h=(1-x*x).sqrt();k=3+x
    L=2*k-2*h*h;q=(L-(L*L-4*k*k*x*x).sqrt())/(2*k*k)
    v=1-3*q;g=(1-x+h/(1-2*q).sqrt())/2
    T=2*(1-2*q)+2*q*g;b=T-1-2*I(2).sqrt()/3-g
    z=b+v+q*(1+g);f=-(b+v*g+q*(1+g));s=v+f
    polar=1-3*v*(1-h)/(2*s+2*z)
    assert (v-polar).lo>Q('.00236228772')
    tilt=(1-(1+x)*q-h*(1-2*q).sqrt())/2
    assert (1-k*q).lo>0 and (tilt-q).lo<=0<=(tilt-q).hi
    print('Minimax loss per unit normalized planar-polar mass',float((v-polar).lo))
    ell=2;k=6-ell*(1-x);L=2*k-2*ell*h*h
    q=(L-(L*L-4*k*k*x*x).sqrt())/(2*k*k);t=ell*q;v=1-4*q
    g=(1-x+h/(1-2*t).sqrt())/2;b=-Q(4,5)
    z=v+b+q*(1+2*g);f=-(b+q*(1+2*g)+v*g);s=v+2*f
    assert min(z.lo,f.lo)>0
    pol=1-4*v*(1-h)/(2*s+4*z)
    assert (v-pol).lo>Q('.00718690872')
    tilt=(1-(1+x)*t-h*(1-2*t).sqrt())/2
    assert (1-k*q).lo>0 and (tilt-q).lo<=0<=(tilt-q).hi
    print('Ququart minimax loss per normalized planar-polar mass',float((v-pol).lo))
    for d in (3,4):
        # Explicit member of the vanishing-floor family, t=1/K^2, m=K^4.
        K=100;t=Q(1,K**2);eps=2*t-t*t;m=K**4
        bound=2*(t/2+(I(eps)/2).sqrt().hi)/(1-t/2)+Q(2*d,m*eps)
        assert bound<Q('.021')
        v=Q(99,100);q=(1-v)/d
        assert q*(1-eps/2)>eps and (d-2)*q+eps<1
        # For every K>=100, sqrt(eps/2)<=1/K, and eps>=1/K^2.
        assert 4*(1+1/Q(2*K))/K+Q(2*d,K*K)<Q('.042')

def symmetric():
    # All inequalities involving algebraic w are enclosed by treating the signed
    # affine endpoint values independently (lambda is nonnegative).
    w3=I(Q('.79312841385727'),Q('.79312841385728'));w2=I(Q(2,3)).sqrt()
    target=Q(3,5);q=(1-target)/4;a=(1+w2)/2
    times=Q(7,2)
    assert ((times*(target+q)-1)/(times*a-1)).lo>1-times*q
    h=1/(3-2*w2)
    assert Q('.73152523')<h.lo<h.hi<Q('.73152524')
    for test in (Q(0),Q(1)):
        # Affine target coefficients for the two-plane separation.
        for w in (Q(0),Q(1)):
            q=(1-test)/4
            assert 4*((1-w)*test+(1-2*w)*q)==(3-2*w)*test+1-2*w
    import verify_threshold as th
    roots=[I(*u) for u in (th.d,th.m,th.h)]
    total=sum(roots);actual=(total*total/3-1)/2
    assert w3.lo<actual.lo<=actual.hi<w3.hi
    for k,w in ((2,w2),(3,w3)):
        fidelity=(1+(k-1)*w)/k
        overlap=1/I(k+1).sqrt()
        assert fidelity.lo>((overlap*fidelity.sqrt()+(1-overlap*overlap).sqrt()*(1-fidelity).sqrt())*(overlap*fidelity.sqrt()+(1-overlap*overlap).sqrt()*(1-fidelity).sqrt())).hi
        if k==2:assert (1-w*w).lo<=Q(1,3)<=(1-w*w).hi
        else:assert ((k-1)*w-I(Q(k,k+1)).sqrt()).lo>0
    for name,bb,target in [
        ('tet',[(2,4,w2),(1,1,I(1))],'.76742346'),
        ('flaghesse',[(3,9,w3),(1,1,I(1))],'.60978938'),
        ('double',[(2,4,w2),(1,1,I(1)),(1,1,I(1))],'.71220911'),
        ('sicsic',[(2,4,w2),(2,4,w2)],'.55304714')]:
        d=sum(k for k,n,w in bb);lo=Q(target)-Q(2,10**7);hi=Q(target)+Q(2,10**7)
        # Relax or tighten the two eigenvalue coefficients by a uniform scalar
        # perturbation. Feasibility strictly below the requested lower bracket
        # is tested with PSD and budget slack by raising v toward the upper test.
        def test(v,b,relax):
            q=(1-v)/d;limits=[(Q(0),Q(1)),(Q(1),Q(-1))];options=[]
            for k,n,w in bb:
                a=w+(1-w)/k;e=(1-w)/k
                vals=[(v+q,-a)]
                if k>1:vals.append((q,-e))
                if k<d:vals.append((q,I(0)))
                options.append(vals)
                limits.extend((z,h.hi if relax else h.lo) for z,h in vals)
            for combi in product(*options):
                p=Q(1);r=I(-1)
                for j,((k,n,w),(z,h)) in enumerate(zip(bb,combi)):
                    weight=Q(k,n)*(n-(j==b))
                    p-=weight*z;r-=weight*h
                limits.append((p,r.hi if relax else r.lo))
            l,u=Q(0),Q(1)
            for z,h in limits:
                if h>0:l=max(l,-z/h)
                elif h<0:u=min(u,-z/h)
                elif z<0:return False
            return l<=u
        assert any(test(lo,b,False) for b in range(len(bb)))
        assert not any(test(hi,b,True) for b in range(len(bb)))
        print(name,'canonical',float(lo),float(hi))
        if name in ('flaghesse','tet'):
            k,n,w=bb[0];d=k+1
            # k[(1-w)v+(1-kw)(1-v)/d]=1-w
            opt=((1-w)-k*(1-k*w)/d)/(k*(1-w)-k*(1-k*w)/d)
            q=(1-opt)/d;l=k*q/(1-w)
            assert (l-k*q).lo>0 and l.hi<1
            A=opt+q-l*(w+(1-w)/k)
            assert A.lo>0
            expect=Q('.75002734' if k==3 else '.76742346')
            assert expect-Q('.0000001')<opt.lo<=opt.hi<expect+Q('.0000001')
            print(name,'optimized exact root',float(opt.lo),float(opt.hi))

def run():
    universal();floor_identities();algebra();symmetric()
    import zipfile,sys
    from frame_replay import check
    manifest=['adv3','adv4','double','tet','flaghesse','minframe3','minframe4','fourier-3-200','fourier-3-908','fourier-4-200','opordinary3','opordinary4','oprepaired_pgm3','opweighted3','opweighted4','random-3-9-0','random-3-9-2','random-4-10-0','random-4-13-2','random-4-16-0','sicsic','wh']
    manifest += ['axial-3-'+x for x in ('10','200','500','900','894','8944')]
    manifest += ['axial-4-'+x for x in ('10','200','500','900','9025')]
    for name in manifest:check('cert_'+name+'.gz')
if __name__=='__main__':run()
