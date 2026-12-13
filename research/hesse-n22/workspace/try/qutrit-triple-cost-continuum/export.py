from fast import *
from collapse import sample,calculate
import json
d=np.load(src/"richer.npz")
z=np.round(d['z']*1.e11).astype(np.int64)
Path("quadratic.json").write_text(json.dumps(z.tolist(),separators=(',',':'))+"\n")
w,s,p=sample()
C=np.zeros((1,12))
C[0,1::4]=s
R=np.array([[0,0,1,0,0,*map(float,w)]])
G=rowscore(R,C,d['args'])[0]
print("raw score",G@d['z'],"rounded",G@z/1.e11)
err=abs(G[:522]-np.array(list(map(float,calculate(w,s,p))))).max()
print("free restriction error",err,"signed channel 79",G[601])
assert err<1.e-12 and G[601]==0.
