# First-order test, symmetric bodies of revolution in R^d: X={(y,z): |y|<=rho(z)}, y in R^{d-1}.
# f_X(theta) = A_X(u)/V_X, u=(sin th e1, cos th). Need f_K < f_L for all theta (K subset L).
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma
def kap(n): return np.pi**(n/2)/gamma(n/2+1)
def f(rho, zmax, d, th):
    V = kap(d-1)*quad(lambda z: rho(z)**(d-1), -zmax, zmax, limit=200)[0]
    s, c = np.sin(th), np.cos(th)
    if s < 1e-12: return kap(d-1)*rho(0)**(d-1)/V
    g = lambda z: max(rho(z)**2 - (z*c/s)**2, 0)**((d-2)/2)
    return kap(d-2)*quad(g, -zmax, zmax, limit=400, points=[0])[0]/s/V
if __name__ == '__main__':
    for d in [3,4,5,6,8,10]:
        r = 1.0; h = d; R = r*d/(d-1)
        cyl = lambda z: r
        bic = lambda z: R*(1-abs(z)/h)
        ths = np.linspace(0, np.pi/2, 31)
        rat = [f(cyl,1,d,t)/f(bic,h,d,t) for t in ths]
        print(d, 'max ratio fK/fL', max(rat), 'at', ths[int(np.argmax(rat))], np.round(rat[::5],4))
