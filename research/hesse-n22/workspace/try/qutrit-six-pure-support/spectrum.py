from harmonic import *
def spectral():
    # T=sum_i u_i H P_i H.  r=max eigenvalue, l=min eigenvalue.
    # t=s-1 = r+l, 0<=l<=r<=1
    s0=Q(env("LO"))
    s1=Q(env("S"))
    r0=Q(env("RLO"))
    r1=Q(env("RHI"))
    l0=max(Q(0),s0-1-r1)
    l1=min(r1,s1-1-r0)
    # 1/5 tr(T^2) = E(u^2 (1-x)^2+4uv*tr(H X H Y))
    m=xx-herm(0,1,2).tr()+x*y
    for b,sign in [(r0*r0+l0*l0,1),(r1*r1+l1*l1,-1)]:
        yield ('purity',),1,[orient(2,[(mul(U,U),I*((1-x)*(1-x)*sign)),(mul(U,V),I*(m*(4*sign))),(O,I*(one*(-b*sign/5)))])]
    # B=I-sum_i u_i X_i = H-T
    for h in powers(RNG):
        for w in [O,U,sub(O,U)]:
            for t,sg in [(1-l0,1),(1-r1,-1)]:
                if not t:continue
                for i,N in [(0,I),(0,Z),(0,I-Z),(2,I)]:
                    yield ('Hspec',i),1,[orient(i,[(w,N*h*(t*(1-x)-1)*sg),(mul(w,U),N*h*sg),(mul(w,V),N*h*xx*(4*sg))])]
                yield ('Bspec',),1,[orient(0,[(w,((I-Z)*t-I)*h*sg),(mul(w,U),X*h*sg),(mul(w,V),Y*h*(4*sg))])]
def b5(D,a):
    yield from blocks4(D,a)
    yield from spectral()
if __name__=="__main__":
    vis=Q(env("VIS",".79313"))
    P=sdp.wt.info(b5(int(sys.argv[1]),(1-vis)/3))
    solver.solve([P],int(env('IT',48)),float(env('TOL',2.e-8)))
