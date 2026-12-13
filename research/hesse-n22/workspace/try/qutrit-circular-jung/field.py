from couple import *
def optimize(s,t,tau,F,prt=False):
    # Three reduced complex unknowns and a common upper bound on the ellipse gauges
    H=np.eye(13)
    u=H[0]+1j*H[1];r=H[2]+1j*H[3];v=H[4]+1j*H[5]
    y=s*s*t*t*(t*t-1+0j)/(1+t*t)-1+2j*s*t*t*np.sqrt(1+t*t+s*s*t*t)/(1+t*t)
    U=[u,r,-t*t*(s*s*u+r)]
    V=[v,s*s*v-tau*(s*s*u+r),s*s*t*t*v-tau*t*t*r]
    diff=(1-t*t-2j*np.sqrt(1+t*t+s*s*t*t)/s) if s else 0.
    c=[0.,F*(-1+(s*s*(1-t*t)-2j*s*np.sqrt(1+t*t+s*s*t*t))/(1+t*t)),-F*y]
    blocks=[];b=[];cones=[]
    for i in range(3):
        for j,k in enumerate((-1j,1j)):
            z=U[i]+k*V[i]
            blocks.append(np.stack([H[6+2*i+j],z.real,z.imag]))
            b.extend([0.,(k*c[i]).real,(k*c[i]).imag])
            cones.append(cl.SecondOrderConeT(3))
        blocks.append((2*H[-1]-H[6+2*i]-H[7+2*i])[None,:])
        b.append(0.)
        cones.append(cl.NonnegativeConeT(1))
    T=cl.DefaultSolver(sp.csc_matrix((13,13)),H[-1],-sp.csc_matrix(np.vstack(blocks)),np.array(b),cones,settings()).solve()
    if prt:print(s,t,T.status,T.x[-1],T.x[:6])
    return T.x[-1],T.x[:6]
if __name__=="__main__":
    for a0,b0 in [(0,0),(1,1),(0,.5),(.1,0),(.4,.7),(.8,.96),(.9,.95)]:
        optimize(a0,b0,1/16,.892,True)
    for tau,F in [(.0625,.892),(.06,.892),(.05,.887),(.08,.899),(.1,.908)]:
        z=np.linspace(0,1,25)
        print(tau,F,max((optimize(s,t,tau,F)[0],s,t)for s,t in product(z,z)))
