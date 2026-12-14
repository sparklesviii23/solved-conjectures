from gains import *
from shape import param
def wide(U,p,y,R):
    J=triples(len(U));UJ=U[J];D=abs(np.linalg.det(UJ))**2;pr=27*D*np.prod(p[J],axis=1)
    s=y/3;z=np.roll(y,1)*np.roll(y,2);H=z/z.sum();b=1.5*(3-R)/z.sum();n=H@H
    h=(abs(U)**2@H)[J].sum(1);l=(abs(U)**2@s)[J].sum(1)
    F=(abs(np.cross(UJ,np.roll(UJ,1,axis=1)))**2@(H**2)).sum(1)
    B=(3-h)/2-b*l;K=(1-n)*np.sqrt(R/3)
    E=F+K*np.sqrt(l*D)-B*B
    sq=K*K*l*D-(B**2-F)**2
    return np.array([pr@E,pr@sq,max(pr@E,pr@sq),np.max(E)])
if __name__=='__main__':
    for t in (1,.75,.45,.2,.05,.001):
        for r in (.087,.14,.25,.5,.8,1):
            if t==r==1:continue
            y=param(t,r);R=upper(y).sum()
            data=[]
            for name,U,p in frames():
                vals=[]
                for j in range(50):
                    X=U@np.linalg.qr(mat(3,3))[0] if j>5 else U[:,list(__import__('itertools').permutations(range(3)))[j]]
                    vals.append(wide(X,p,y,R))
                data.append(vals)
            Z=np.stack(data)
            print('t %.4f r %.3f'%(t,r),'min',np.round(Z.min((0,1)),6),'combined per frame',np.round(Z.min(1)[:,2],5),flush=True)
