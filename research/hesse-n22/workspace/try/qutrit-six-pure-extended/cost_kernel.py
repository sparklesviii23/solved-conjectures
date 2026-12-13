"""PSD couplings between projected harmonics and ordinary-cost features."""
from tensor import *
import tensor

def crosses():
    # z* Y (I-Z) X z and z*Y(I-Z) A z with the latter left as an operator
    d=w(2,1,0).tr()-x*y
    dc=w(0,1,2).tr()-x*y
    Yb=w(2,1)-Z*y
    bY=w(1,2)-Z*y
    yield (Yb+bY)*Q(1,2)
    yield (Yb*d+bY*dc)*Q(1,2)
def coupling(a):
    s=Q(env("S"))
    # alpha*(1-alpha)*sum u_i s_i <= (1-alpha*(3-4alpha))*s-1
    bound=((1-a*(3-4*a))*s-1)/(a*(1-a))
    if env("SBOUND"):bound=Q(env("SBOUND"))
    assert bound>0
    C1,C2=crosses()
    Ixz=I-Z
    for q,(K,L,n) in enumerate(pairs()):
        basis=[(0,u,r,r0) for u in [O,U] for r,r0 in [(one,one),(x,y),(x*x,y*y)][:n+1]]
        basis+=[(k,U,r,r0) for k in (1,2) for r,r0 in [(one,one),(x,y)][:min(2,n+1)]]
        a0=one if q==3 else x*(1-x)
        if q in (3,5):basis+=[(3,U,one,one)]
        for adj in range(1+int(q in (3,5))):
            cols=[]
            for i,(l,u,f,fr) in enumerate(basis):
                for j,(k,v,g,gr) in enumerate(basis[:i+1]):
                    if l==0:
                        r=orient(2,[(mul(u,flip(v)),I*(f*gr*K)),(mul(u,v),I*(f*g*L*Q(1,4)))])
                    elif k==0:
                        if l<=2:
                            op=(I if l==1 else Z)*K
                            diag=(I if l==1 else Z)*L
                        else:
                            op=C1 if q==3 else C2
                            diag=Z*(x*a0*(-1))
                        r=orient(0,[(mul(U,flip(v)),op*(f*gr)),(mul(U,v),diag*(f*g*Q(1,4)))])
                    else:
                        if l<=2:
                            op=(I if (k==l==1) else Z)*L
                        elif k<=2:
                            op=Z*(x*a0*(-1 if k==1 or adj else 0))
                        else:
                            op=((I-Z) if adj else Z*2)*a0
                        r=orient(0,[(U,op*(f*g*bound*Q(1,4)))])
                    cols.append(r if i==j else {t:y*2 for t,y in r.items()})
            yield ("cc",q,adj),len(basis),cols
def joint(a):
    yield from signblocks('min2')
    yield from capblocks('min2')
    yield from ids('min2')
    yield from more('min2')
    yield from capop()
    yield from low(int(env("LOC",6)),a,'min2')
    yield from coupling(a)
def go(d):
    vis=Q(env("VIS",".79313"))
    tensor.auxiliary=joint
    info=setup(d,(1-vis)/3)
    solver.solve([info],int(env('IT',75)),float(env('TOL',2.e-8)))
if __name__=="__main__":go(int(sys.argv[1]))
