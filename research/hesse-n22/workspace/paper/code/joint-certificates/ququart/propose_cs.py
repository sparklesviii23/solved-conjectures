"""Generate candidate coefficients for the simultaneous qubit-block construction."""
import os
for var in ('OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS','OMP_NUM_THREADS'):
    os.environ[var]='1'
import numpy as np,clarabel,scipy.sparse as sp,json,sys,gzip,itertools,time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from cs_cone import pass_table
ROOT=Path(__file__).resolve().parent

from itertools import combinations
sys.path.insert(0,str(ROOT.parents[1]/'reducible'))
import double_solve as d
e=d.q;k=np.sqrt(1-2*e)
def setup(n=4,scale=.7848):
    edges=list(combinations(range(n),2))
    E=len(edges);dim=7*E+1;eye=np.eye(dim);mu=eye[-1];rows=np.zeros((4*n,dim));A=[];h=[];ks=[]
    for j,(i,l) in enumerate(edges):
        w=eye[j*7];u=eye[j*7+1:j*7+4];v=eye[j*7+4:j*7+7]
        for r,z in [(i,u),(l,v)]:
            rows[4*r]+=w;rows[4*r+1:4*r+4]+=z
        T=[(u+v)/(2*e),(u-v)/(2*k)]
        for c in range(5):
            for r in range(c+1):
                z=-(w-mu) if r==c else (-np.sqrt(2)*T[c-3][r] if r<3 and c>=3 else 0.*w)
                A.append(z);h.append(0.)
        ks.append(clarabel.PSDTriangleConeT(5))
    A.extend(rows);h.extend([0.]*(4*n));ks.append(clarabel.ZeroConeT(4*n))
    st=clarabel.DefaultSettings();st.verbose=False;st.max_threads=1;st.chordal_decomposition_enable=False;st.tol_gap_abs=st.tol_feas=1e-8
    s=clarabel.DefaultSolver(sp.csc_matrix((dim,dim)),-mu,sp.csc_matrix(A),np.array(h),ks,st)
    def solve(c,n,sc=None):
        h[-len(rows):]=np.column_stack((c,(scale if sc is None else sc)*c[:,None]*n)).ravel()
        s.update(b=np.array(h));sol=s.solve();return np.array(sol.x)
    return solve
def batch(keys):
    S=get_solver()
    out=[]
    for key in keys:
        c,n=d.geometry(key)
        def test(signal):
            z=S(c,n,signal)
            if z[-1]<2.6e-7:return None
            data=np.rint(z[:-1]*10**9).astype(np.int64).tolist()
            return data if pass_table(data) else None
        data=test(.7848)
        if data is not None:
            out.append((key,0,data))
        else:
            data=test(.7841)
            out.append((key,1,data))
    return out

solver=None
def get_solver():
    global solver
    if solver is None: solver=setup()
    return solver

def run():
    special=set(map(tuple,json.loads((d.root/'double_pending.json').read_text())))
    keys=list(special)
    with gzip.open(d.root/'double_edges.gz','rt') as f:
        for line in f:
            key,data=json.loads(line)
            if not pass_table(data):
                keys.append(tuple(key))
    print('fallback coarse nodes',len(keys),flush=True)
    start=time.monotonic()
    cnt=low=0;bad=[]
    with ProcessPoolExecutor(max_workers=5) as pool,gzip.open(ROOT/'cs_repair.gz','wt',compresslevel=3) as f:
        for rs in pool.map(batch,(keys[i:i+48] for i in range(0,len(keys),48)),chunksize=1):
            for key,flag,data in rs:
                if data is None:bad.append(key)
                else:
                    f.write(json.dumps([key,flag,data],separators=(',',':'))+'\n')
                    low+=flag
            cnt+=len(rs)
            if cnt%4800==0: print(cnt,low,len(bad),round(time.monotonic()-start),flush=True)
    (ROOT/'cs_pending.json').write_text(json.dumps(bad))
    print('done',cnt,low,bad,round(time.monotonic()-start),flush=True)

if __name__=='__main__':
    run()
