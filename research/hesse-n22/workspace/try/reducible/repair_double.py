"""Three difficult nodes use edge-dependent flag leakage."""
import double_solve as d
from itertools import combinations
import numpy as np, clarabel, scipy.sparse as sp, json
out=[]
for key in json.loads((d.root/'double_pending.json').read_text()):
    c,n=d.geometry(key)
    dim=55
    eye=np.eye(dim);mu=eye[-1]
    rows=np.zeros((20,dim));A=[];rhs=[];cones=[]
    for e,(i,j) in enumerate(combinations(range(4),2)):
        w=eye[9*e];u=eye[9*e+1:9*e+4];v=eye[9*e+4:9*e+7]
        s,t=eye[9*e+7:9*e+9]
        for k,vec,x in ((i,u,s),(j,v,t)):
            rows[5*k]+=w;rows[5*k+1:5*k+4]+=vec;rows[5*k+4]+=x
        for rad,vec in (((1-d.q)*w+s,u),((1-d.q)*w+t,v),(2*d.q*w-s-t,u+v)):
            A.extend([mu-rad,*vec]);rhs.extend([0.]*4);cones.append(clarabel.SecondOrderConeT(4))
            A.append(mu+rad-w);rhs.append(0.);cones.append(clarabel.NonnegativeConeT(1))
    A.extend(rows);rhs.extend(np.column_stack((c,d.b*c[:,None]*n,np.zeros(4))).ravel());cones.append(clarabel.ZeroConeT(20))
    st=clarabel.DefaultSettings();st.verbose=False
    sol=clarabel.DefaultSolver(sp.csc_matrix((dim,dim)),-mu,sp.csc_matrix(A),np.array(rhs),cones,st).solve()
    print(key,sol.x[-1])
    assert sol.x[-1]>1e-7
    out.append([key,np.rint(np.array(sol.x[:-1])*1e9).astype(int).tolist()])
(d.root/'double_repair.json').write_text(json.dumps(out))
