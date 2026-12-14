from pretest import *
def detail(U,p,y,R):
    J=triples(len(U));UJ=U[J];D=abs(np.linalg.det(UJ))**2;pr=27*D*np.prod(p[J],axis=1)
    s=y/3; z=np.roll(y,1)*np.roll(y,2);H=z/z.sum();b=1.5*(3-R)/z.sum();n=H@H
    h=(abs(U)**2@H)[J].sum(1);l=(abs(U)**2@s)[J].sum(1)
    F=(abs(np.cross(UJ,np.roll(UJ,1,axis=1)))**2@(H**2)).sum(1)
    B=(3-h)/2-b*l
    K=(1-n)*np.sqrt(R/3)
    E=F+K*np.sqrt(l*D)-B*B
    stat=np.column_stack([l-1,h-1,F-.75*n, np.sqrt(l*D)-np.sqrt(.375),E])
    C=stat.T@(pr[:,None]*stat)
    return pr@E, pr@stat, C
if __name__=='__main__':
    for t in (0,np.pi/6,np.pi/3):
        for d in [.25,.5,1.,1.22,1.4,1.8,2.4]:
            y=eig(d,t)
            if min(y)<0:continue
            R=upper(y).sum()
            for name,U,p in list(frames())[:2]:
                E,means,C=detail(U,p,y,R)
                print('angle %.4f d %.2f '%(t,d),name[:5],'E %.6f'%E,'xE,hE,FE,DE,EE',C[-1].round(5),'slope',np.round(C[0]/C[0,0],4))
