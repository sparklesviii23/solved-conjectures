"""Lemma 1: symbolic Einstein tensor of the exterior metric, axisymmetric case, arbitrary m(u), a(u), f(u,q)."""
import sympy as sp
u,r,q,ph=sp.symbols('u r q phi',real=True)
m=sp.Function('m')(u); a=sp.Function('a')(u); f=sp.Function('f')(u,q)
w=1-q**2
# sphere metric e^{-2f}(dq^2/w + w dphi^2), boost field V^q = a*w (sign fixed by Kinnersley: g_uq=+a r^2)
S=sp.exp(-2*f)
def lap0(h): return sp.diff(w*sp.diff(h,q),q)
K=sp.exp(2*f)*(1+lap0(f))
V=a*w
# r-linear term: volume expansion rate of the sphere metric along d_u - V : L = f_u - V f_q  + (1/2)div V... 
lnPu=sp.diff(f,u)-V*sp.diff(f,q)+sp.diff(V,q)/2   # div of V = dV/dq (density 1 in q)
guu=-(K-2*m/r)-2*r*(-1)*lnPu*1 + r**2*S*V**2/w
g=sp.zeros(4)
g[0,0]=guu; g[0,1]=g[1,0]=-1; g[0,2]=g[2,0]=r**2*S*V/w
g[2,2]=r**2*S/w; g[3,3]=r**2*S*w
X=[u,r,q,ph]
gi=g.inv().applyfunc(sp.simplify)
G=[[[sum(gi[i,l]*(sp.diff(g[l,j],X[k])+sp.diff(g[l,k],X[j])-sp.diff(g[j,k],X[l])) for l in range(4))/2 for k in range(4)] for j in range(4)] for i in range(4)]
def Ric(j,k):
    return sum(sp.diff(G[i][j][k],X[i])-sp.diff(G[i][j][i],X[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(4)) for i in range(4))
bad=0
for (j,k) in [(1,1),(0,1),(1,2),(2,2),(3,3),(0,2)]:
    R=sp.simplify(Ric(j,k)); bad+=R!=0; print('Ricci',j,k,'=',R)
F=-sp.diff(m,u)+3*m*lnPu+sp.exp(2*f)*lap0(K)/4
res=sp.simplify(Ric(0,0)*r**2/2-F); bad+=res!=0
print('r^2 R_uu/2 - F =',res); print('PASS' if not bad else 'FAIL'); raise SystemExit(int(bad))
