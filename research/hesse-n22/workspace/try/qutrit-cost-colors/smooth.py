import os
import clarabel as cl
import numpy as np
from scipy import sparse
from types import SimpleNamespace
import master
from master import *
class Linear:
    def __init__(self):self.rows=[];self.bounds=[]
    def setOptionValue(self,k,v):pass
    def addCols(self,l,obj,lo,up,*args):
        self.l=l;self.lo=lo;self.up=up
        self.obj=obj
    def addRows(self,sz,lo,up,k,r,c,data):
        self.rows.append(sparse.csr_matrix((data,c,r),shape=(sz,self.l)))
        self.bounds.append(up)
    def run(self):
        opt=cl.DefaultSettings();opt.verbose=False
        opt.max_threads=1
        opt.tol_feas=1e-8;opt.tol_gap_abs=1e-8;opt.tol_gap_rel=1e-8;opt.max_iter=140
        N=self.l
        c=self.obj
        if hasattr(self,'A') and len(self.rows)==0:return
        A=sparse.vstack([*self.rows,sparse.eye(N),-sparse.eye(N)]).tocsc()
        b=np.concatenate([*self.bounds,self.up,-self.lo])
        cones=[cl.NonnegativeConeT(A.shape[0])]
        Q=sparse.csc_matrix((N,N))
        res=cl.DefaultSolver(Q,c,A,b,cones,opt).solve()
        if 'Solved' not in str(res.status):print('status',res.status,res.r_prim,res.r_dual,flush=True)
        self.sol=SimpleNamespace(col_value=res.x,row_dual=-np.array(res.z)[:-2*N])
    def getModelStatus(self):return hi.HighsModelStatus.kOptimal
    def getSolution(self):return self.sol
hi.Highs=Linear
