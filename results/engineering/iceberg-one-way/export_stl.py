"""Writes a closed triangle mesh (binary STL, unit = radius of the ball with the same volume).  usage: export_stl.py shape.json out.stl [n]"""
import sys,json,struct,numpy as np
a=sys.argv[1:]; sys.argv=[sys.argv[0],'none']
from test_shape import mesh,tet,Gauge
d=json.load(open(a[0])); c=np.array(d['c']); g=Gauge([tuple(q) for q in d['nm']]); n=int(a[2]) if len(a)>2 else 80
X,F=mesh(lambda x,y,z:1/g.val(c,np.stack([x,y,z],-1)),n,2*n); X=X/(3*tet(X[F])[0]/4/np.pi)**(1/3); P=X[F]; N=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); N/=np.linalg.norm(N,axis=1)[:,None]
r=np.zeros(len(F),dtype=[('n','<f4',3),('p','<f4',(3,3)),('a','<u2')]); r['n']=N; r['p']=P; open(a[1],'wb').write(b'convex body that floats in one stable position'.ljust(80)+struct.pack('<I',len(F))+r.tobytes()); print(len(F),'triangles')
