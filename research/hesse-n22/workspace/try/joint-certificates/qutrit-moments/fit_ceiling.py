"""Find exact-eligible scalar tests limiting the residual-average certificate on Hesse."""
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
from scipy.stats import qmc
from fit_stars import enhanced
import json
from pathlib import Path
def main(v):
    pts=np.concatenate([qmc.Sobol(4,scramble=True,seed=80).random_base2(11),np.random.default_rng(41).choice(np.arange(5)/4,size=(3000,4))])
    rays=np.round(1000*np.sqrt(np.array([pts[:,1],(1-pts[:,1])*pts[:,2],(1-pts[:,1])*(1-pts[:,2])]).T)).astype('int64')
    norm=(rays*rays).sum(1);p=rays**2/norm[:,None]
    t=np.round(1000*pts[:,0]).astype('int64')/1000;sign=(pts[:,3]>.5).astype('int64')
    mat=enhanced(t,p[:,0],np.clip(p[:,1]/np.maximum(1-p[:,0],1e-9),0,1),sign).real
    # repeated Hesse draws at x=1/4
    SX=enhanced(1,.25,0,1).real
    hpoint=np.array([.5,.25-1/9,0,0,0,0,0,(-1/12)**2+4*(-1/12)/3,0,0])
    RY=3*hpoint[:,None,None]*np.eye(3)-SX
    # constant in w+v*recovery is v/81
    hstar=np.array([2,8/9,0,0,0,0,0,4/3,0,0])
    obj=np.r_[np.array([0,0,2/3,-4/9,2/9,0,2/3,0,0,0])+v/27*hstar,np.repeat(v*8/27,2)]
    ar=[];br=[];saved=[]
    def add(f,i,axis,weights):
        numbers=np.round(axis*100000).astype('int64')
        vec=numbers.astype(float).copy()
        if f: vec[2]*=np.sqrt(3)
        vec/=np.linalg.norm(vec)
        co=np.zeros(12);co[:10]=np.einsum('i,kij,j->k',vec,weights,vec)
        if f:co[9+f]=-1
        ar.append(-co);br.append(2/3 if f==2 else 1/3)
        saved.append((f,int(t[i]*1000+.1),rays[i].tolist(),int(sign[i]),numbers.tolist()))
    z=np.zeros(12)
    for lp in range(30):
        for f,mm in enumerate((mat,SX[None],RY[None])):
            M=np.einsum('nqij,q->nij',mm,z[:10])+(2/3 if f==2 else 1/3)*np.eye(3)
            if f:M-=z[9+f]*np.eye(3)
            L,V=np.linalg.eigh(M)
            for i in np.argsort(L[:,0])[:16]:
                vec=V[i,:,0]
                if f: vec[2]/=np.sqrt(3)
                add(f,i,vec,mm[i])
        sol=linprog(-obj,A_ub=ar,b_ub=br,bounds=[(-10,10)]*12,method='highs')
        z=sol.x
        if lp>1 and abs(z).max()<9 and sol.fun+v*(1-1/81)>.0002:
            ix=np.flatnonzero(np.abs(sol.ineqlin.marginals)>1e-7)
            if len(ix)==12:
                print('cap',-sol.fun+v/81,'tests',len(ix),'dual',sol.ineqlin.marginals[ix])
                Path(__file__).with_name('ceiling_data.json').write_text(json.dumps({'v':str(v),'tests':[saved[j] for j in ix]}))
                break
if __name__=='__main__':
 import sys
 main(float(sys.argv[1]))
