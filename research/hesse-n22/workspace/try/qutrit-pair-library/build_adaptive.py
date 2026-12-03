"""Price orthogonal columns by sampling scalar compression thresholds, then fit a simulator."""
import sys, json, gzip
from itertools import combinations
import numpy as np
from scipy.linalg import qr
from build_joined import here, g, simplex, F
from search_libraries import a
from verify_joined import r, verify_basis

def price(W):
    triples=np.array(list(combinations(range(9),3)))
    a0,b,c=triples.T
    A=W[a0]-W[c]; D=W[b]-W[c]
    eig,U=np.linalg.eigh(D)
    props=[]
    for frac in (.02,.15,.35,.55,.75,.92,.99):
        l=eig[:,1]+frac*(eig[:,2]-eig[:,1])
        dif=l[:,None]-eig
        vals=np.stack((dif[:,1]*dif[:,2],dif[:,0]*dif[:,2],dif[:,0]*dif[:,1]),axis=1)
        B=(U*vals[:,None,:])@U.conj().swapaxes(1,2)
        def vectors(mu):
            x=np.linalg.eigh(A-mu[:,None,None]*B)[1][:,:,-1]
            expectation=np.einsum('bi,bij,bj->b',x.conj(),B,x).real
            return x,expectation
        lo=np.zeros(len(l));hi=np.ones(len(l))
        for _ in range(18):
            _,ev=vectors(hi)
            if max(ev)<=1e-10:break
            hi=np.where(ev>0,2*hi,hi)
        for _ in range(22):
            mid=(lo+hi)/2
            _,ev=vectors(mid)
            lo=np.where(ev>0,mid,lo);hi=np.where(ev>0,hi,mid)
        x,_=vectors(hi)
        unit=np.eye(3)[np.argmin(abs(x),axis=1)]
        y=unit-x*np.sum(x.conj()*unit,axis=1)[:,None]
        y/=np.linalg.norm(y,axis=1)[:,None]
        V=np.stack((y,np.cross(x,y).conj()),axis=2)
        eigvec=np.linalg.eigh(V.conj().swapaxes(1,2)@D@V)[1]
        props.append(np.concatenate([x[:,:,None],V@eigvec[:,:,::-1]],axis=2))
    return np.concatenate(props)

def adaptive_basis(P,row,rad,den):
    if 'free' in row:return r.rounded_basis(row['free'],den),F(0)
    return verify_basis(P,row,rad,den)

def run():
    data=json.loads(gzip.decompress((here/'joined-certificate.json.gz').read_bytes()))
    den=data['denom'];g.DENOM=den
    def dec(encoded,divisor):
        v=np.array(encoded,dtype=float)/divisor
        return v[...,0]+1j*v[...,1]
    R=dec(data['rays'],data['rays_denom'])
    R/=np.linalg.norm(R,axis=1)[:,None];P=a.outer(R)
    rows=list(data['library'])
    B=np.array([np.linalg.qr(dec(row['vectors'],den).T,mode='complete')[0] for row in rows])
    for step in range(12):
        for d in range(1,10):
            a.MAPPING_CACHE[len(B),d]=a.mapping(len(B),d)
        v,W,_=a.lp(P,B)
        print(step,len(B),v,flush=True)
        if v>.795:break
        trial=price(W)
        sc=np.einsum('bkl,ikm,bml->bli',trial.conj(),W,trial).real.max(axis=2).sum(axis=1)
        # Keep winning sampled basis for each distinct triple, then the best eight.
        scores=sc.reshape(-1,84)
        ix=np.arange(84)+84*scores.argmax(axis=0)
        ix=ix[np.argsort(sc[ix])[-8:]]
        extra=trial[ix];rows.extend(dict(free=g.quantize(z.T[:2])) for z in extra)
        B=np.concatenate((B,extra))
    lib=[dict(row,cols=[g.coords(np.outer(x,x.conj())) for x in z.T]) for row,z in zip(rows,B)]
    v,w=g.fit(P,lib)
    inds=np.flatnonzero(w[:,0]>1e-11)
    eligible=[(i,j,z) for i in inds for j,z in enumerate(lib[i]['cols'])]
    _,_,piv=qr(np.array([z for i,j,z in eligible]).T,pivoting=True)
    fit=dict(real=False,denom=den,visibility=str(F(int(v*10**11),10**11)),
             reserve=[[int(list(inds).index(eligible[k][0])),eligible[k][1]] for k in piv[:9]],
             clocks=[dict(rows[i],weight=p,responses=[simplex(np.maximum(z,0),den) for z in w[i,1:].reshape(3,9)]) for i,p in zip(inds,simplex(w[inds,0],den))])
    proj,rad=r.frame_certificate(data)
    for lower in (F(7969,10000),F(795,1000),F(794,1000),F(7932,10000),F(79,100),F(785,1000)):
        if lower>=F(fit['visibility']):continue
        try:r.final_bounds(fit,proj,rad,F(0),lower,basis_verifier=adaptive_basis)
        except AssertionError:continue
        fit['certified']=str(lower)
        (here/'adaptive-certificate.json.gz').write_bytes(gzip.compress(json.dumps(fit,separators=(',',':')).encode(),mtime=0))
        print('rigorous',lower,'active extra',sum('free' in row for row in fit['clocks']))
        return
    raise ValueError('No certificate met the proposed margins')

if __name__=='__main__':run()
