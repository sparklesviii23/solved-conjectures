from scout import *
def estimate(h,rho=0.,gamma=.25,c=0.,q=V):
    u=4*h*h;v=(1-h)**2
    a=(1-h)/(1+3*h); f=a*a+(1-a)**2/2; N=h*h+v/2
    R=q+(1-q)*f
    D=(1-N)**2*R*3/8
    L=2/3*(2-x-y)
    A=u*(1-x)+v*(1-y)
    mean=u/2+v
    # E(sum(A)-9q^2)^2=81 q4-54q² EA+3EA²+6E gi²
    # g_i^2 <= (M+m) g_i - M m
    m=gamma*u+.75*v;M=1.5*mean
    G=(L*(3*A**2+(6*(M+m)-54*q*q)*A)-6*M*m+81*q**4)/81
    X=M0[:7];p=.125;rhs=B[:7]-p
    sol=linprog(-G,A_ub=-X[2:],b_ub=-rhs[2:],A_eq=np.vstack([np.ones(len(x)),X[:2]]),b_eq=np.r_[1-p,rhs[:2]],method='highs')
    return D+sol.fun-p*G[-1],D,sol
M0=M
for h in np.arange(.45,.901,.025):
    print(round(h,3),*[round(estimate(h,gamma=g)[0],5) for g in [.25,.42,.52,.56]])
