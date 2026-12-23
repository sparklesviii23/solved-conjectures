"""body_*.json (one quarter of the integer vertices) to a list of vertices and facets for certify_shape.  usage: mesh.py body.json out.txt"""
import json,sys,numpy as np
from scipy.spatial import ConvexHull
q=json.load(open(sys.argv[1]))['quarter']; S=sorted({(a*x,b*y,z) for x,y,z in q for a in (1,-1) for b in (1,-1)}); X=np.array(S,float)/2**30; H=ConvexHull(X); F=H.simplices.copy(); n=H.equations[:,:3]
c=np.einsum('ij,ij->i',np.cross(X[F[:,1]]-X[F[:,0]],X[F[:,2]]-X[F[:,0]]),n)<0; F[c]=F[c][:,[0,2,1]]
with open(sys.argv[2],'w') as f: f.write('%d %d\n'%(len(S),len(F))+'\n'.join('%d %d %d'%s for s in S)+'\n'+'\n'.join('%d %d %d'%tuple(t) for t in F)+'\n')
