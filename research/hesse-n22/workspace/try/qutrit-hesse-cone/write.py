"""Round the two search matrices. No numerical claim is used for acceptance."""
import numpy as np,gzip,json
D=np.load('orbit.npz')
def mat(H):return np.rint(10**11*H).astype(np.int64).tolist()
s=json.dumps([mat(D['Ki']),mat(D['T'])],separators=(',',':')).encode()
open('witness.gz','wb').write(gzip.compress(s,mtime=0))
