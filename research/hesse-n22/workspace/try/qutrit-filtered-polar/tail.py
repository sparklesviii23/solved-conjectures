from best import *
def simple(t,z):
    return 3*a*(1+z)
def stronger(t,z):
    h=(1-a)*(t+1-2*z)/2
    return 6*a*z+a*(1-z)+h-np.sqrt(max(0,h*h-4*a*q*(t-z)*(1-z)))
def tail(t,z):
    return z+(2*(t+1)*z+t*(3-np.sqrt(8)))/(t+2+2*z)
if __name__=='__main__':
    from scipy.optimize import brentq
    for t in (1,1.3,1.5,2,2.5,3,4,5,8,10,20,50,100,1000):
        print('t',t,'roots',*[round(brentq(lambda z:f(t,z)-tail(t,z),0,1),6) for f in (simple,stronger)])
