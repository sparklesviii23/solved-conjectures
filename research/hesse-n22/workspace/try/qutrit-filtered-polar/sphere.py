from tail import *
def ell(t,z):
    return z+((t+1)*z+2*t*(1-np.sqrt(8)/3))/(t+1+z)
if __name__=='__main__':
    from scipy.optimize import brentq
    for t in (1,1.3,1.5,2,2.5,3,4,5,8,10,20,50,100,1000):
        print('t',t,'roots',*[round(brentq(lambda z:f(t,z)-ell(t,z),0,1),6) for f in (simple,stronger)])
