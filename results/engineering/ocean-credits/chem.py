"""Seawater CO2 chemistry (total scale, surface pressure). C = DIC, A = total alkalinity, both in mol/kg; p = pCO2 in atm.
Constants: K0 Weiss (1974); K1, K2 Lueker et al. (2000); KB Dickson (1990); Kw Millero (1995); total boron Uppstrom (1974)."""
import numpy as np
def constants(T,S):
    t=np.asarray(T,float)+273.15; S=np.asarray(S,float); q=np.sqrt(S); L=np.log(t)
    K0=np.exp(-60.2409+93.4517*(100/t)+23.3585*np.log(t/100)+S*(.023517-.023656*(t/100)+.0047036*(t/100)**2))
    K1=10**-(3633.86/t-61.2172+9.6777*L-.011555*S+.0001152*S*S); K2=10**-(471.78/t+25.929-3.16967*L-.01781*S+.0001122*S*S)
    KB=np.exp((-8966.9-2890.53*q-77.942*S+1.728*S*q-.0996*S*S)/t+148.0248+137.1942*q+1.62142*S-(24.4344+25.085*q+.2474*S)*L+.053105*q*t)
    Kw=np.exp(148.9652-13847.26/t-23.6521*L+(118.67/t-5.977+1.0495*L)*q-.01615*S)
    return K0,K1,K2,KB,Kw,.000416*S/35
def state(h,A,k):
    """h and alkalinity -> C, p, first and second derivatives of p(C,A), eta=-pA/pC, and the limit slope m_minus"""
    K0,K1,K2,KB,Kw,B=k; d=h*h+K1*h+K1*K2; d1=2*h+K1
    n=K1*h+2*K1*K2; f=n/d; f1=K1/d-n*d1/d**2; f2=-2*K1*d1/d**2-2*n/d**2+2*n*d1**2/d**3
    u=h*h/d; u1=2*h/d-h*h*d1/d**2; u2=2/d-4*h*d1/d**2-2*h*h/d**2+2*h*h*d1**2/d**3
    g=B*KB/(KB+h)+Kw/h-h; g1=-B*KB/(KB+h)**2-Kw/h**2-1; g2=2*B*KB/(KB+h)**3+2*Kw/h**3
    C=(A-g)/f; F=C*f1+g1; hA=1/F; hC=-f/F; Fh=C*f2+g2                      # C f(h)+g(h)=A
    hAA=-Fh*hA*hA/F; hCA=-(f1*hA+Fh*hA*hC)/F; hCC=-(2*f1*hC+Fh*hC*hC)/F
    p=C*u; pC=u+C*u1*hC; pA=C*u1*hA
    pCC=2*u1*hC+C*(u2*hC*hC+u1*hCC); pCA=u1*hA+C*(u2*hA*hC+u1*hCA); pAA=C*(u2*hA*hA+u1*hAA)
    D=pCA**2-pCC*pAA; mm=(-pCA-np.sqrt(np.maximum(D,0)))/pCC
    return dict(C=C,p=p/K0,pC=pC/K0,pA=pA/K0,pCC=pCC/K0,pCA=pCA/K0,pAA=pAA/K0,eta=-pA/pC,D=D,mminus=mm,R=C*pC/p)
def solve_h(C,A,k):
    lo,hi=np.full(np.broadcast(C,A).shape,1e-11),np.full(np.broadcast(C,A).shape,1e-4); K0,K1,K2,KB,Kw,B=k
    for _ in range(70):
        h=np.sqrt(lo*hi); r=C*(K1*h+2*K1*K2)/(h*h+K1*h+K1*K2)+B*KB/(KB+h)+Kw/h-h-A; lo=np.where(r>0,h,lo); hi=np.where(r>0,hi,h)
    return np.sqrt(lo*hi)
def pco2(C,A,k):
    h=solve_h(C,A,k); K0,K1,K2=k[:3]; return C*h*h/(h*h+K1*h+K1*K2)/K0
def newton(R,A,kap,k,h):
    """solve C + kap*p(C,A) = R for the unknown h"""
    K0,K1,K2,KB,Kw,B=k; x=np.log(h)
    for _ in range(60):
        h=np.exp(x); d=h*h+K1*h+K1*K2; nn=K1*h+2*K1*K2; f=nn/d; f1=K1/d-nn*(2*h+K1)/d**2; g=B*KB/(KB+h)+Kw/h-h; g1=-B*KB/(KB+h)**2-Kw/h**2-1
        C=(A-g)/f; C1=(-g1-C*f1)/f; u=h*h/d; u1=2*h/d-h*h*(2*h+K1)/d**2; F=C+kap*C*u/K0-R; F1=C1+kap*(C1*u+C*u1)/K0; s=F/(F1*h); x=x-np.clip(s,-1,1)
        if abs(s).max()<1e-14: break
    h=np.exp(x); return (A-(B*KB/(KB+h)+Kw/h-h))*(h*h+K1*h+K1*K2)/(K1*h+2*K1*K2),h
