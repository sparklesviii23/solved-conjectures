"""Round 2 checks (ANALYSIS-15): Frostman/Crofoot invariance (Theorem A), automorphism
invariance, Question-2 failure transferred to simple zeros (Corollary C2), horocycle identity
(Lemma H). Finite Blaschke products, quadrature on T (integrands are trigonometric/rational,
so quadrature is spectrally accurate)."""
import sys, numpy as np
sys.path.insert(0, '..')
from ttolib import tm_basis, blaschke, kernel_coeffs, disk_grid
rng = np.random.default_rng(7)
M = 1 << 14
zeta = np.exp(2j*np.pi*np.arange(M)/M)

def frostman_zeros(a, c):
    """zeros of (B-c)/(1-conj(c)B): roots of prod(z-a_j) - c prod(1-conj(a_j) z)."""
    p = np.poly1d([1.0+0j])
    q = np.poly1d([1.0+0j])
    for aj in a:
        p = p*np.poly1d([1, -aj]); q = q*np.poly1d([-np.conj(aj), 1])
    return np.roots((p - c*q).coeffs)

def tto(E, F, phi):
    """matrix <A_phi e_m, f_n> over quadrature, E,F basis values on zeta."""
    return (np.conj(F)*phi) @ E.T / M

print("== N4 Theorem A (Crofoot transform) ==")
a = 0.85*np.sqrt(rng.random(5))*np.exp(2j*np.pi*rng.random(5))
c = 0.55-0.3j
ac = frostman_zeros(a, c)
B = blaschke(a, zeta); Bc = (B-c)/(1-np.conj(c)*B)
print("max |Bc - blaschke(zeros)| up to constant:",
      np.ptp(np.angle(Bc/blaschke(ac, zeta))) < 1e-8)
E = tm_basis(a, zeta); F = tm_basis(ac, zeta)
JE = np.sqrt(1-abs(c)**2)*E/(1-np.conj(c)*B)
U = tto(JE, F, np.ones(M))            # U[l,k] = <J e_k, f_l>
print("unitarity |U*U - I| =", abs(U.conj().T@U - np.eye(5)).max())
print("J e_k in K_Bc: residual =", abs(JE - (U.T@F)).max())
K = 6
coef = rng.normal(size=2*K+1)+1j*rng.normal(size=2*K+1)
phi = sum(coef[k+K]*zeta**k for k in range(-K, K+1))
psi = phi*abs(1-np.conj(c)*B)**2/(1-abs(c)**2)
A = tto(E, E, phi); Ac = tto(F, F, psi)
print("|U A U* - A_psi| =", abs(U@A@U.conj().T - Ac).max())
lam = np.array([0.3+0.2j, -0.7j, 0.95*np.exp(1j), 0.2])
hB = kernel_coeffs(a, lam); hC = kernel_coeffs(ac, lam)
print("|<J h_l, h^c_l>| (should be 1):", np.round(abs(np.sum(np.conj(hC)*(U@hB), 0)), 12))
CB = np.conj(zeta)*np.conj(E)*B          # C_B e_k
CBc_JE = np.conj(zeta)*np.conj(JE)*Bc    # C_{Bc} J e_k
J_CB = np.sqrt(1-abs(c)**2)*CB/(1-np.conj(c)*B)
print("|C_Bc J - J C_B| on basis =", abs(CBc_JE - J_CB).max())
G = disk_grid(depths=np.arange(0, 10.01, 0.5), maxpts=300)
def rho(Amat, z):
    Cm = kernel_coeffs(z, G)
    return np.linalg.norm(Amat@Cm, axis=0).max(), np.linalg.norm(Amat.conj().T@Cm, axis=0).max()
print("rho_r, rho_d on K_B  :", np.round(rho(A, a), 10), " norm", round(np.linalg.norm(A, 2), 10))
print("rho_r, rho_d on K_Bc :", np.round(rho(Ac, ac), 10), " norm", round(np.linalg.norm(Ac, 2), 10))

print("== N4b automorphism invariance ==")
al = 0.4+0.5j
bal = (al-zeta)/(1-np.conj(al)*zeta)
Eb = tm_basis(a, bal)                       # e_k o b_alpha
VE = np.sqrt(1-abs(al)**2)/(1-np.conj(al)*zeta)*Eb
Bb = blaschke(a, bal)                       # B o b_alpha, zeros b_alpha(a_j)
zb = (al-a)/(1-np.conj(al)*a)
Fb = tm_basis(zb, zeta)
W = tto(VE, Fb, np.ones(M))
print("V unitary onto K_{B o b_al}: |W*W-I| =", abs(W.conj().T@W-np.eye(5)).max(),
      " residual", abs(VE-(W.T@Fb)).max())
phib = sum(coef[k+K]*bal**k for k in range(-K, K+1))
Ab = tto(Fb, Fb, phib)
print("|W A W* - A_{phi o b_al}| =", abs(W@A@W.conj().T - Ab).max())
print("rho on K_{B o b_al}:", np.round(rho(Ab, zb), 10))

print("== N5 Q2 failure moved to simple zeros (Corollary C2) ==")
r = 0.6
for N in (4, 9, 16, 25):
    zs = r**(1/N)*np.exp(2j*np.pi*np.arange(N)/N)   # zeros of (z^N - r)/(1 - r z^N)
    Fz = tm_basis(zs, zeta)
    psiN = np.conj(zeta)**(N-1)*abs(1-r*zeta**N)**2/(1-r**2)
    AN = tto(Fz, Fz, psiN)
    GN = disk_grid(depths=np.arange(0, 14.01, 0.25), maxpts=600)
    Cm = kernel_coeffs(zs, GN)
    rr = np.linalg.norm(AN@Cm, axis=0).max(); rd = np.linalg.norm(AN.conj().T@Cm, axis=0).max()
    print(f"N={N:2d} simple zeros on |z|={r**(1/N):.4f}: ||A||={np.linalg.norm(AN,2):.6f} "
          f"rho_r={rr:.4f} (bound N^-1/2={N**-0.5:.4f}) rho_d={rd:.4f}")

print("== N6 horocycle identity (Lemma H) ==")
for h, y in ((1.0, 1.0), (0.37, 2.2), (5.0, 0.3)):
    cc = 2*np.pi/h; rr = np.exp(-cc*y)
    w = rng.normal(size=6)*3 + 1j*np.abs(rng.normal(size=6))*2 + 0.05j
    lhs = np.sin(np.pi*(w-1j*y)/h)/np.sin(np.pi*(w+1j*y)/h)
    S = np.exp(1j*cc*w)
    rhs = -(S-rr)/(1-rr*S)
    P = np.ones_like(w)
    P *= (w-1j*y)/(w+1j*y)
    for k in range(1, 20001):
        P *= ((w-1j*y)**2-(k*h)**2)/((w+1j*y)**2-(k*h)**2)
    print(f"h={h} y={y}: |sin-ratio + b_r(S)| = {abs(lhs-rhs).max():.2e}, "
          f"|sym. Blaschke product (k<=2e4) - sin-ratio| = {abs(P-lhs).max():.2e}")
