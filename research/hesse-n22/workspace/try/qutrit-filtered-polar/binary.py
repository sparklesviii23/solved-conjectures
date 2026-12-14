from pretest import *
def binth(U,p,y,R):
    W=U*y/np.sqrt((abs(U)**2@y)[:,None])
    V=W@W.conj().T
    s=V.diagonal().real
    x=s[:,None]+s
    K=.5*(x+np.sqrt((x*x-4*abs(V)**2).clip(0)))
    return K.max()-R
if __name__=='__main__':
    for t in (0,np.pi/6,np.pi/3):
        for d in [.25,.5,1.,1.22,1.4,1.8,2.4]:
            y=eig(d,t)
            if min(y)<0:continue
            R=upper(y).sum()
            data=[]
            for name,U,p in frames():
                vals=[]
                for j in range(500):
                    X=U@np.linalg.qr(mat(3,3))[0] if j else U
                    vals.append(binth(X,p,y,R))
                data.append(min(vals))
            print('angle %.4f d %.2f '%(t,d),np.round(data,6))
