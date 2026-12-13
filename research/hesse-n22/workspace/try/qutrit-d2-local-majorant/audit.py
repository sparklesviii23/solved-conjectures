"""Replay finite local scores. The impossibility theorem in Result.md is analytic."""
from prices import *
def check(tag):
    t=dict(np.load(tag+'.npz'))
    R=t['R'];c=t['c'];J=t['J'];A=t['A'];w=t['w'];m=t['mu'];alpha=t['alpha'].item()
    args=tuple(t['args']);d=t['d'].item()
    fixed_trace=tag in ('equal','rich')
    X,_=fixed(R,np.ones((len(R),3))/3,args)if fixed_trace else features(R,*args)
    assert np.max(abs(w-det(R)**float(t['k'])))<1.e-12
    y=np.einsum('tki,k->ti',X,c)
    margins=np.einsum('ti,ti->t',y[J],A)+alpha*w[J]-t['b']
    Q=build(R)[1];z=A.reshape(-1,3,4)
    T=np.einsum('nli,ijk->nljk',z,P)
    B=Q[J]@T@adj(Q[J])
    s=z[:,:,0]+z[:,:,1]
    err=max(np.max(abs(s.sum(1)-1)),np.max(d*s-np.linalg.eigvalsh(T)[:,:,0]))
    if fixed_trace:err=max(err,np.max(abs(s-1/3)))
    errloss=0.
    for i in np.flatnonzero((m>1.e-6)&(w[J]>1.e-12)):
        v=instance(False,1.e-9).eval(B[i],np.ones(3))[0]
        errloss=max(errloss,float(t['b'][i]-w[J[i]]*v))
    print(tag,'V',round(1-3*alpha,9),'geometry',len(R),'cuts',len(J),'LP min',margins.min(),'cost error',err,'active loss overshoot',errloss,'last separation min',t['slack'].min(),flush=True)
    assert err<1.e-5 and errloss<1.e-6 and min(margins)>-1.e-6
if __name__=="__main__":
    print('isotropic pair lower bound',(1-1/np.sqrt(2))/4,'alpha',ah,'universal visibility ceiling',(1+3/np.sqrt(2))/4)
    for tag in ['initial','broad','isotropic','equal','rich']:check(tag)
