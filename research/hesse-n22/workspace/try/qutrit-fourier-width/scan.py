"""Numerical Fourier triangle width and polar eigenbasis tests."""
from pathlib import Path
from itertools import combinations,permutations
import numpy as np
W=np.exp(2j*np.pi/3); I=np.eye(3);VH=(1+4*np.cos(np.pi/9))/6
perm=np.asarray(list(permutations(range(3))),int)
def star(a):return a.conj().swapaxes(-1,-2)
def unitary(Z):
    u,s,v=np.linalg.svd(Z)
    return u@v,s
def score(B,A):
    # distinct assignments within the triple, scaled to visibility
    allw=np.einsum('tij,tkil,tlj->tkj',B.conj(),A,B,optimize=True).real
    s=np.trace(A,axis1=-2,axis2=-1).real.sum(axis=-1)
    return 1-3*np.min(allw[:,np.arange(3)[None,:],perm].sum(2),axis=1)/s
def fourier(A):
    G=A-I*np.trace(A,axis1=-2,axis2=-1)[...,None,None]/3
    return -np.einsum('tjkl,j->tkl',G,np.array([1,W,W**2]))
def eig(U):
    _,B=np.linalg.eigh((1+.271j)*U+(1-.271j)*star(U))
    return B
def tests(r,p,A):
    j=np.asarray(list(combinations(range(len(p)),3)))
    w=abs(np.linalg.det(r[j]))**4*np.prod(p[j],axis=1)
    a=A[j]
    S=np.trace(a,axis1=-2,axis2=-1).real.sum(axis=-1)
    Z=fourier(a)
    F,d=unitary(Z)
    B=eig(F)
    U=unitary(r[j].swapaxes(-1,-2))[0]
    vr=score(U,a);vf=score(B,a);up=2*d.sum(axis=-1)/S
    assert np.min(up-vf)>-2.e-8
    test=np.stack([vr,vf,np.maximum(vr,vf),up],axis=1)
    m=np.hstack([test.max(0),np.average(test,weights=w*S,axis=0)])
    return m
def hesse(t):
    Z=np.array([np.roll(np.array([0,1,-np.exp(1j*t)*W**j])/np.sqrt(2),i) for i in range(3) for j in range(3)])
    return Z,np.full(9,1./9),I-Z[:,:,None]*Z[:,None,:].conj()
def trials():
    for t in (0,np.pi/9,.001,.1,.2):
        yield 'phase'+str(round(t,6)),*hesse(t)
    for name in ['first','random','floors']:
        for f in sorted(Path('../qutrit-d2-biased-master',name).glob('*.npz')):
            d=np.load(f)
            if 's' not in d or 'A' not in d:continue
            yield name+'/'+f.stem,d['r'],d['u']/3,d['A']*d['s'][:,None,None]
if __name__=='__main__':
    allm=[];names=[]
    for name,r,p,A in trials():
        m=tests(r,p,A);allm.append(m);names.append(name)
        print(name,*['%.10f'%x for x in m])
    D=np.stack(allm)
    print('TOTAL',len(D))
    for j in range(8):
        i=D[:,j].argmin()
        print('column',j,names[i],'worst',D[i,j],'shortfalls',sum(D[:,j]<VH-1e-8))
