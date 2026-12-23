"""polyhedron with integer vertices (unit 2^-30) near the optimised body; symmetric in x->-x and y->-y; volume defect of the facets compensated locally"""
import sys,json,numpy as np
J=sys.argv[1]; n=int(sys.argv[2]); out=sys.argv[3]; SH=sys.argv[4]; sys.argv=[sys.argv[0],'none']; sys.path.insert(0,J)
from shape_opt import Gauge
from scipy.spatial import ConvexHull
d=json.load(open(J+'/'+SH)); c=np.array(d['c']); g=Gauge([tuple(q) for q in d['nm']]); print('rho',d['rho'],'nm',d['nm'][:4],len(d['nm']))
rad=lambda o:1/g.val(c,o)
# rings of nearly equal spacing: ring i has 4*k_i points, symmetric under both reflections
P=[[0,0,1.]]; th=np.linspace(0,np.pi,n+1)
for i in range(1,n):
    k=max(1,int(round(np.sin(th[i])*2*n/4))); ph=np.arange(4*k)*2*np.pi/(4*k); P+= [[np.sin(th[i])*np.cos(a),np.sin(th[i])*np.sin(a),np.cos(th[i])] for a in ph]
P.append([0,0,-1.]); o=np.array(P); r=rad(o); 
f=np.ones(len(o)); 
for it in range(3):
    X=o*(r*f)[:,None]; H=ConvexHull(X); F=H.simplices; A,B,C=X[F[:,0]],X[F[:,1]],X[F[:,2]]
    # defect: radial gap at 7 interior points of each facet
    gap=0; W=[(1/3,1/3,1/3,.225)]+[(a,b,c_,.1259391805) for a,b,c_ in ((.7974269853,.1012865073,.1012865073),(.1012865073,.7974269853,.1012865073),(.1012865073,.1012865073,.7974269853))]+[(a,b,c_,.1323941527) for a,b,c_ in ((.0597158717,.4701420641,.4701420641),(.4701420641,.0597158717,.4701420641),(.4701420641,.4701420641,.0597158717))]
    ar=np.linalg.norm(np.cross(B-A,C-A),axis=1)
    for a,b,c_,w in W: Y=a*A+b*B+c_*C; R=np.linalg.norm(Y,axis=1); gap=gap+w*(rad(Y/R[:,None])/R-1)
    s=np.zeros(len(o)); t=np.zeros(len(o)); np.add.at(s,F.ravel(),np.repeat(gap*ar,3)); np.add.at(t,F.ravel(),np.repeat(ar,3)); f*=1+s/t; print('gap mean %.2e max %.2e'%((gap*ar).sum()/ar.sum(),abs(gap).max()),len(F))
X=o*(r*f)[:,None]; q=np.rint(abs(X)*2**30).astype(np.int64)*np.sign(np.where(abs(X)<1e-12,0,X)).astype(np.int64); q[abs(X)<1e-12]=0
S={tuple(v) for v in q.tolist()}; assert all((-a,b,c_) in S and (a,-b,c_) in S for a,b,c_ in S); H=ConvexHull(q/2**30); print('vertices',len(q),'on hull',len(H.vertices)); Q=sorted(v for v in S if v[0]>=0 and v[1]>=0); json.dump(dict(unit='2^-30',rho=d['rho'],quarter=Q),open(out,'w'),separators=(',',':'))
