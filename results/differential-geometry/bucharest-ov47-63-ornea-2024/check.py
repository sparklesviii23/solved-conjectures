# Replay: python3 -I check.py   (pure Python, no dependencies)
# Numerical sanity checks for proof.md (OV Question 47.63).
#  (1) Lemma 2: for the Vaisman metric with potential phi_f = e^f |z|^2 on the Hopf surface
#      (C^2\0)/<2>, f basic (C^*-invariant), Ric(omega^2) = pi^* Ric(eta), eta the transversal form.
#  (2) Example 5.3: omega_eps = dd^c phi/phi, phi = |z|^2 + eps Re(z1^2), satisfies
#      Ric(omega^2) = (n/2) dd^c log phi and has non-constant |theta|, so it is not Vaisman.
import cmath, math

class HD:  # hyper-dual number a + b e1 + c e2 + d e1e2 (e1^2=e2^2=0)
    __slots__ = ("a","b","c","d")
    def __init__(s,a,b=0.0,c=0.0,d=0.0): s.a,s.b,s.c,s.d=a,b,c,d
    def __add__(s,o):
        o = o if isinstance(o,HD) else HD(o); return HD(s.a+o.a,s.b+o.b,s.c+o.c,s.d+o.d)
    __radd__=__add__
    def __sub__(s,o):
        o = o if isinstance(o,HD) else HD(o); return HD(s.a-o.a,s.b-o.b,s.c-o.c,s.d-o.d)
    def __rsub__(s,o): return HD(o)-s
    def __mul__(s,o):
        o = o if isinstance(o,HD) else HD(o)
        return HD(s.a*o.a, s.a*o.b+s.b*o.a, s.a*o.c+s.c*o.a, s.a*o.d+s.b*o.c+s.c*o.b+s.d*o.a)
    __rmul__=__mul__
    def fn(s,f0,f1,f2):  # apply scalar function with derivatives f0,f1,f2 at s.a
        return HD(f0, f1*s.b, f1*s.c, f1*s.d + f2*s.b*s.c)
    def __truediv__(s,o):
        o = o if isinstance(o,HD) else HD(o)
        inv = o.fn(1/o.a, -1/o.a**2, 2/o.a**3); return s*inv
    def __rtruediv__(s,o): return HD(o)/s
def hexp(x): e=math.exp(x.a); return x.fn(e,e,e)
def hlog(x): return x.fn(math.log(x.a),1/x.a,-1/x.a**2)

def real_hessian(F, p):
    n=len(p); H=[[0.0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            v=[HD(p[k], 1.0 if k==i else 0.0, 1.0 if k==j else 0.0) for k in range(n)]
            H[i][j]=F(v).d
    return H

def complex_hessian(F, p):
    # p = [x1,y1,x2,y2]; returns matrix F_{j kbar} = (1/4)(d_xj - i d_yj)(d_xk + i d_yk) F
    H=real_hessian(F,p); m=len(p)//2; C=[[0j]*m for _ in range(m)]
    for j in range(m):
        for k in range(m):
            xj,yj,xk,yk=2*j,2*j+1,2*k,2*k+1
            C[j][k]=0.25*(H[xj][xk] + 1j*H[xj][yk] - 1j*H[yj][xk] + H[yj][yk])
    return C

def det2(M): return M[0][0]*M[1][1]-M[0][1]*M[1][0]

def ddbar_fd(G, p, h=1e-4):
    # complex Hessian of a real function G (evaluated in floats) by central differences
    m=len(p)//2; C=[[0j]*m for _ in range(m)]
    def d2(a,b):
        def ev(da,db):
            q=list(p); q[a]+=da; q[b]+=db; return G(q)
        return (ev(h,h)-ev(h,-h)-ev(-h,h)+ev(-h,-h))/(4*h*h)
    for j in range(m):
        for k in range(m):
            xj,yj,xk,yk=2*j,2*j+1,2*k,2*k+1
            C[j][k]=0.25*(d2(xj,xk)+1j*d2(xj,yk)-1j*d2(yj,xk)+d2(yj,yk))
    return C

EPS=0.3
# ---------- (1) Lemma 2 on the Hopf surface ----------
def phi_f(v):  # v = [x1,y1,x2,y2] as HD; phi = |z|^2 exp(EPS |z1|^2/|z|^2)
    a=v[0]*v[0]+v[1]*v[1]; b=v[2]*v[2]+v[3]*v[3]; r=a+b
    return r*hexp(EPS*a/r)
def logvol(q):  # log( omega^2 / Euclidean ) up to a constant = log det(phi_{jk}) - 2 log phi
    C=complex_hessian(phi_f,q); D=det2(C).real
    ph=phi_f([HD(t) for t in q]).a
    return math.log(D)-2*math.log(ph)
def Phi(v):  # transversal potential on CP^1 chart w=z2/z1:  log(1+|w|^2) + EPS/(1+|w|^2)
    s=1+v[0]*v[0]+v[1]*v[1]; return hlog(s)+EPS/s
def log_eta(q):  # log of eta coefficient Phi_{w wbar}
    return math.log(complex_hessian(Phi,q)[0][0].real)
worst=0.0
for z1,z2 in [(1+0.2j,0.5-0.3j),(0.7j,1.1+0.4j),(-0.6+0.8j,0.3+0.1j),(2.0,-1.0+1.5j)]:
    q=[z1.real,z1.imag,z2.real,z2.imag]
    R=ddbar_fd(logvol,q)            # Ric(omega^2) = -i ddbar logvol  -> compare matrices of ddbar
    w=z2/z1; qw=[w.real,w.imag]
    r=ddbar_fd(log_eta,qw)[0][0]    # Ric(eta) = -i ddbar log eta, coefficient r
    dw=[-z2/z1**2, 1/z1]             # dw = dw/dz1 dz1 + dw/dz2 dz2
    P=[[r*dw[j]*dw[k].conjugate() for k in range(2)] for j in range(2)]
    err=max(abs(R[j][k]-P[j][k]) for j in range(2) for k in range(2))
    worst=max(worst,err)
    print("Lemma2  z=(%s,%s)  max|Ric(omega^2)-pi*Ric(eta)| = %.2e   |Ric| ~ %.3f"%(z1,z2,err,abs(R[0][0])))
print("Lemma2 worst error %.2e  ->  %s"%(worst,"PASS" if worst<1e-5 else "FAIL"))

# ---------- (2) Example 5.3: omega_eps on the standard Hopf surface ----------
E2=0.5
def phi_e(v):  # |z|^2 + E2 Re(z1^2) = x1^2+y1^2+x2^2+y2^2 + E2 (x1^2 - y1^2)
    return v[0]*v[0]+v[1]*v[1]+v[2]*v[2]+v[3]*v[3]+E2*(v[0]*v[0]-v[1]*v[1])
def logvol_e(q):
    C=complex_hessian(phi_e,q); return math.log(det2(C).real)-2*math.log(phi_e([HD(t) for t in q]).a)
def logphi_e(q): return math.log(phi_e([HD(t) for t in q]).a)
worst=0.0
for z1,z2 in [(1+0.2j,0.5-0.3j),(0.7j,1.1+0.4j),(-0.6+0.8j,0.3+0.1j)]:
    q=[z1.real,z1.imag,z2.real,z2.imag]
    R=ddbar_fd(logvol_e,q); L=ddbar_fd(logphi_e,q)
    # Ric = -i ddbar logvol ; (n/2) dd^c log phi = (n/2)*2 i ddbar log phi = 2 i ddbar log phi (n=2)
    err=max(abs(-R[j][k]-2*L[j][k]) for j in range(2) for k in range(2))
    worst=max(worst,err)
print("Ex5.3   max|Ric(omega^2)-(n/2)dd^c log phi| = %.2e  ->  %s"%(worst,"PASS" if worst<1e-5 else "FAIL"))
# |theta|^2_g = |d phi|^2_{g~}/phi with g~ the Kaehler metric of dd^c phi = 2i ddbar phi
def theta_norm2(q):
    C=complex_hessian(phi_e,q); g=[[2*C[j][k] for k in range(2)] for j in range(2)]  # omega~ = i g_{jk} dz dzbar
    # gradient: |dphi|^2_{g} = 2 g^{j kbar} phi_j phi_kbar  (real 1-form norm for omega = i g dz^dzbar)
    v=[HD(t) for t in q]; ph=phi_e(v).a
    # phi_j = (1/2)(d_x - i d_y) phi
    gr=[]
    for j in range(2):
        vx=[HD(q[k],1.0 if k==2*j else 0.0) for k in range(4)]; vy=[HD(q[k],1.0 if k==2*j+1 else 0.0) for k in range(4)]
        gr.append(0.5*(phi_e(vx).b-1j*phi_e(vy).b))
    dt=det2(g); ginv=[[g[1][1]/dt,-g[0][1]/dt],[-g[1][0]/dt,g[0][0]/dt]]
    s=sum(ginv[k][j]*gr[j]*gr[k].conjugate() for j in range(2) for k in range(2))
    return 2*s.real/ph
a=theta_norm2([1,0,0,0]); b=theta_norm2([0,1,0,0]); c=theta_norm2([0,0,1,0])
print("Ex5.3   |theta|^2 at (1,0),(i,0),(0,1): %.6f %.6f %.6f  -> non-constant: %s"%(a,b,c,"PASS" if abs(a-b)>1e-3 else "FAIL"))
