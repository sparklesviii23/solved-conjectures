from scout import *
def cap(s):
    # Sum of top eigenvalues of the rank-one update at 3 flat amplitudes
    z=np.sqrt(s);return np.linalg.eigvalsh(3*al*np.diag(s)+v*np.outer(z,z))[-1]
def axis(r):
    s=np.array([r,1,1])/(r+2)
    return s
def weights(U,p,s):
    t=triples(len(p)); D=abs(np.linalg.det(U[t]))**2
    pr=27*np.prod(p[t],axis=1)*D
    h=abs(U)**2@s; Z=U*s; C=Z[t]; L=h[t].sum(1)
    G=C@C.conj().transpose(0,2,1)
    w=np.trace(G,axis1=-2,axis2=-1).real; F=.5*(w*w-(abs(G)**2).sum((1,2)))
    norm=np.sqrt(np.linalg.eigvalsh(G).clip(0)).sum(1)**2/L
    return t,pr,D,L,w,F,norm
def test(U,p,s):
    t,pr,D,L,w,F,norm=weights(U,p,s)
    R=cap(s);den=(1-s@s)/2
    B=((R*L-w).clip(0))**2/4
    pos=2*np.prod(s)*np.sqrt(R*L*D);good=pos+F-B
    sq=pos**2-(B-F).clip(0)**2
    m=norm-R
    return np.array([pr@sq/den**4, pr@good/den**2,pr@m/den,pr@(D*m)/(pr@D)/den,m[pr>1.e-12].max()/den])
if __name__=='__main__':
    for r in [0,.001,.1,.25,.5,.98,1.02,1.5,2,3,5,10,20,100]:
        s=axis(r)
        z=[]
        for name,U,p in frames():
            for j in range(60):
                Q=np.linalg.qr(mat(3,3))[0]
                z.append(test(U@(Q if j%3 else I),p,s))
        print('r',r,'cap',round(cap(s),5),'min',np.round(np.min(z,0),7),'negative',np.sum(np.array(z)<-1.e-8,0),flush=True)
