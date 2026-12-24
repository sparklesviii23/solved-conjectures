"""Checks for Theorem C ingredients and the separation constant of Corollary B2."""
import sys, numpy as np
sys.path.insert(0, '..')
from ttolib import tm_basis, blaschke
rng = np.random.default_rng(11)
M = 1 << 14; zeta = np.exp(2j*np.pi*np.arange(M)/M)
au = 0.9*np.sqrt(rng.random(6))*np.exp(2j*np.pi*rng.random(6)); aB = np.array([0.5j, -0.3+0.1j])
Bz = blaschke(aB, zeta); uz = blaschke(au, zeta)
Eth = tm_basis(np.concatenate([aB, au]), zeta)    # ONB of K_{B u}: first K_B, then B K_u
Eu = tm_basis(au, zeta)
phi = sum((rng.normal()+1j*rng.normal())*zeta**k for k in range(-5, 6))
def proj(F, E):  # orthogonal projection of functions F (rows) onto span of ONB E
    return (np.conj(E) @ F.T / M).T @ E
f = Eu[2] + 0.3*Eu[4]
lhs = proj(proj(phi*Bz*f[None, :], Eth), Bz[None, :]*Eu)   # P_{BK_u} P_Theta(phi B f)
rhs = Bz*proj(phi*f[None, :], Eu)                          # B P_u(phi f)
print("compression identity |P_{BK_u}A^Theta(Bf) - B A^u f| =", abs(lhs-rhs).max())
lam = 0.6-0.5j
def kern(a, lam, z):
    return (1-np.conj(blaschke(a, np.array([lam]))[0])*blaschke(a, z))/(1-np.conj(lam)*z)
kT = kern(np.concatenate([aB, au]), lam, zeta); kB = kern(aB, lam, zeta); ku = kern(au, lam, zeta)
Bl = blaschke(aB, np.array([lam]))[0]
print("kernel splitting |k^Theta - k^B - conj(B(l)) B k^u| =", abs(kT-kB-np.conj(Bl)*Bz*ku).max())
L = 0.999*np.sqrt(rng.random(20000))*np.exp(2j*np.pi*rng.random(20000))
u0 = abs(blaschke(au, np.array([0j]))[0]); ul = abs(blaschke(au, L))
print("min (1-|u|^2)/(1-|l|^2) =", ((1-ul**2)/(1-abs(L)**2)).min(), ">= (1-|u0|)/(1+|u0|) =", (1-u0)/(1+u0))
for h, y in ((1.0, 1.0), (0.5, 0.2), (3.0, 1.0)):
    k = np.arange(1, 2_000_001); x = 2*y/h
    prod = np.exp(-np.log1p(x**2/k**2).sum())
    print(f"h={h} y={y}: prod_k |kh/(kh+2iy)| = {prod:.10f}, pi x/sinh(pi x) = {np.pi*x/np.sinh(np.pi*x):.10f}")
