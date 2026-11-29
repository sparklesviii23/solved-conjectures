"""A deterministic synthetic example, not the proof of the uniform bound."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
D=3.
t=np.linspace(0,2.4,121)
middle=1.2
def y(p):
    w,A,B,a,b,psi=p
    drive=lambda d:lambda t,x:[w+d+A*np.sin(x[0])+B*np.cos(x[0])]
    options=dict(rtol=1e-11,atol=1e-12,dense_output=True)
    one=solve_ivp(drive(D),[t[0],middle],[psi],**options)
    two=solve_ivp(drive(-D),[middle,t[-1]],one.y[:,-1],**options)
    ph=np.concatenate([one.sol(t[t<=middle])[0],two.sol(t[t>middle])[0]])
    return a+b*np.cos(ph)
v=np.array([-.23,.27,-.18,.4,1.1,.26])
raw=y(v)
noise=np.sin(np.linspace(.1,13,len(t)))
for eps in [1e-3,1e-4,1e-5]:
    fit=least_squares(lambda u:y(u)-raw-eps*noise,
                      v+np.array([.03,-.04,.02,-.02,.02,-.013]),
                      xtol=1e-11,gtol=1e-12,ftol=1e-11)
    e=np.linalg.norm(fit.x-v)
    assert fit.success and e<50*eps, (fit.status,e)
    print(f'noise bound {eps:.0e}; synthetic parameter error {e:.6g}')
