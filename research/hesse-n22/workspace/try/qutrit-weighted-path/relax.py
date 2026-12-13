from base import *
import actions,price
def bound(X):
    a,b,c=X.T
    z=np.sqrt(a*b)
    den=np.sqrt(c+a*b)
    r=z/np.maximum(den,1.e-16)
    return den*np.where(c<1.e-14,1,np.clip(np.maximum(np.sqrt(.75*(1-r*r)),np.sqrt(.75*(1-r*r))+.5*r-scale*r**2),0,1))
def apply(f):
    global scale
    scale=f
    actions.double=price.double=bound
    scan.Fit=Reduced
if __name__=="__main__":
    import sys
    apply(float(sys.argv[1]))
    scan.scan(scan.coarse,float(sys.argv[2]),25,sys.argv[3])
