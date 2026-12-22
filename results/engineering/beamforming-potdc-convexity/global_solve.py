"""Repair: certified global minimum of k on [theta1, theta2] by one-dimensional bisection.
f_mu(alpha) = nu(mu) alpha - mu (sqrt(alpha)-1)^2/eta^2 is a lower bound of k and is concave in alpha,
so min over [a,b] of k >= max over mu of min(f_mu(a), f_mu(b)).  The upper value is the cost of an explicit feasible beamformer w.
Both values are valid up to floating-point rounding."""
import heapq, numpy as np, scipy.linalg as L
from scipy.optimize import minimize_scalar
class Curve:
    def __init__(self, A, G, eta):
        self.A,self.G,self.eta,self.n=A,G,eta,len(A); self.sc=np.trace(A).real/self.n; self.mu=[];self.nu=[]; self.best=(np.inf,None)
        g,U=L.eigh(G); u=U[:,-1]; self.t1=1/(1-eta/g[-1]**.5)**2
        self.lam=L.eigh(G,A,eigvals_only=True)[-1]; self.u_cost=(u.conj()@A@u).real/(g[-1]**.5-eta)**2; self.t2=self.lam*self.u_cost; self.best=(self.u_cost,self.t1)
        for m in [0,*np.logspace(-6,6,61)*self.sc]: self.pencil(m)
    def pencil(self,m):
        e,V=L.eigh(self.G,self.A+m*np.eye(self.n),subset_by_index=[self.n-1]*2); nu=1/e[0]; self.mu.append(m);self.nu.append(nu); w=V[:,0]
        q=np.vdot(w,self.G@w).real**.5; gain=q-self.eta*np.vdot(w,w).real**.5     # ||Qw|| - eta ||w||; scale w so that it equals 1
        if gain>0: self.best=min(self.best,(np.vdot(w,self.A@w).real/gain**2,(q/gain)**2))
        return nu
    def f(self,al): return np.array(self.nu)*al-np.array(self.mu)*(al**.5-1)**2/self.eta**2
    def k(self,al):
        i=int(self.f(al).argmax()); o=np.argsort(self.mu); p=list(o).index(i); lo=self.mu[o[max(p-1,0)]]; hi=self.mu[o[min(p+1,len(o)-1)]]
        h=lambda m:self.pencil(m)*al-m*(al**.5-1)**2/self.eta**2
        if hi>lo: minimize_scalar(lambda m:-h(m),bounds=(lo,hi),method='bounded',options={'xatol':1e-10*max(hi,1e-9)})
        return self.f(al).max()
    def solve(self,tol=1e-6):
        lb=lambda a,b:np.minimum(self.f(a),self.f(b)).max()
        a,b=self.t1,max(self.t2,self.t1); self.k(b); H=[(lb(a,b),a,b)]; n=1
        while H and H[0][0]<self.best[0]*(1-tol):
            _,a,b=heapq.heappop(H); m=(a*b)**.5; n+=1; self.k(m); [heapq.heappush(H,(lb(x,y),x,y)) for x,y in((a,m),(m,b))]
            if n>4000: break
        return self.best[0],self.best[1],min(H[0][0],self.best[0]),n   # feasible value, its alpha, lower bound, evaluations
if __name__=='__main__':
    D=np.diag; t=[('two antennas',D([.5,5.]),D([1.,4.]),.5,2.),('three antennas',D([1,4/121,2/529]),D([4,144/121,576/529]),1.,1.)]
    for name,A,G,e,ex in t:
        v,al,low,n=Curve(A,G,e).solve(); print(f'{name}: feasible value {v:.7f} at alpha {al:.4f}, lower bound {low:.7f}, exact {ex}, {n} evaluations'); assert abs(v-ex)<2e-6*ex and low<=ex*(1+1e-9)
    rng=np.random.default_rng(0); N=[]
    for _ in range(40):
        n=int(rng.integers(2,7)); X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); Y=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); A=X@D(10**rng.uniform(-1,1,n))@X.conj().T; G=Y@Y.conj().T
        v,al,low,m=Curve(A,G,rng.uniform(.1,.9)*L.eigvalsh(G)[-1]**.5).solve(); assert v*(1-1.01e-6)<=low<=v*(1+1e-9); N.append(m)
    print('40 random problems: lower bound within 1e-6 of a feasible value; evaluations median',int(np.median(N)),'max',max(N))
