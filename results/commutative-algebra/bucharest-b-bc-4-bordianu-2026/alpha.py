# Exact definition of alpha, y*, kappa, c for B-BC-4 (Conjecture 3.4).
# Replay: python3 alpha.py   (needs mpmath)
import mpmath as mp
mp.mp.dps = 60
def ystar(al):
    # saddle equation (al-1-y)(1+y) = y(3-al+y)  <=>  2y^2+(5-2al)y-(al-1)=0
    b = 5-2*al
    return (-b + mp.sqrt(b*b + 8*(al-1)))/4
def xlogx(z): return z*mp.log(z)
def phi(al, y):
    m, a = al-1, 2-al
    h = xlogx(m) - xlogx(y) - xlogx(m-y)            # entropy of D = C(mn, yn)
    g = xlogx(a+1+y) - xlogx(a) - xlogx(1+y)         # entropy of A = C((a+1+y)n, (1+y)n)
    return h - g
def F(al): return phi(al, ystar(al))
al = mp.re(mp.findroot(F, mp.mpf("1.817")))
y = ystar(al); m, a = al-1, 2-al
kappa = mp.log(m*(3-al+y)/((m-y)*a))
E0 = mp.log(m*(3-al+y)**3/((m-y)*(1+y)*a**2)) + mp.log(m*(1+y)*a/(y*(m-y)*(3-al+y)))/2
c = -E0/kappa
phi2 = -1/y - 1/(m-y) + 1/(1+y) - 1/(a+1+y)
if __name__ == '__main__':
    print('alpha  =', mp.nstr(al, 40))
    print('y*     =', mp.nstr(y, 40))
    print('kappa  =', mp.nstr(kappa, 30))
    print('E0     =', mp.nstr(E0, 30))
    print('c      =', mp.nstr(c, 30))
    print("phi''  =", mp.nstr(phi2, 20))
    print('check phi(y*) =', mp.nstr(F(al), 5), ' dphi/dalpha =', mp.nstr(mp.diff(F, al), 10))
    # compare with crossing table in notes.md
    tab = {1000:'1815.23148367835',2000:'3632.2388638888',4000:'7266.25268524448',8000:'14534.2807163433',
           16000:'29070.337056494',32000:'58142.449621156',64000:'116286.674827516'}
    for n,v in tab.items():
        d = mp.mpf(v) - al*n - c
        print(n, 'q*-alpha n-c =', mp.nstr(d, 8), ' n*(..) =', mp.nstr(n*d, 6))
