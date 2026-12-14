from best import *
L=np.array([[1,-1,0],[1,1,-2]])/np.sqrt([[2],[6]])
def sharp(s,h,b):
    J=L@(h*.5+b*s)
    Q=np.outer(J,J)-.25*(L*(h*h))@L.T
    return max(0,np.linalg.eigvalsh(Q)[1])/4
def stats(y):
    s=y/3;R=sum(upper(y));D=np.roll(y,1)*np.roll(y,2);h=D/D.sum();n=h@h;b=1.5*(3-R)/D.sum()
    sh=sharp(s,h,b);V=sum((s-1/3)**2)/4;mu=geo(.375);ml=mu-.5*(V+np.sqrt(V*(.375-mu*mu)))
    E=2*n/3-sh+(1-n)*np.sqrt(R/3)*ml-(1-b)**2
    return np.array([n,b,sh,ml,E])
if __name__=='__main__':
    for t in (0,.05,.1,.2,np.pi/6,np.pi/3):
        dmax=-1/np.min(eig(1,t)-1)
        for f in [1.-1.e-7,.99,.95,.9,.8]:
            s=eig(f*dmax,t)
            print('%.4f %.2f '%(t,f),stats(s).round(5))
