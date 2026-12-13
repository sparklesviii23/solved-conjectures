import json
from pathlib import Path
from features import *
import diagonal
z=np.load("updated.npz")['z']
row=(.5,.5,1.,0.)
X=np.array([.246,.265,.112,.150,0.,.265,.112,.150,0.])
p=np.einsum('iab,a,b->i',profile(row,5,6,2,1),X,X)
f=np.array(list(diagonal.values()),float)
np.testing.assert_allclose(f,p,atol=2.e-15)
u=np.round(z*1.e10).astype(np.int64)
print("feature difference",max(abs(f-p)),"raw score",p@z,"rounded score",f@u*1.e-10)
Path("diagonal.json").write_text(json.dumps(u.tolist())+"\n")
