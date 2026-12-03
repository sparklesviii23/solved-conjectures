import numpy as np,sys,warnings
warnings.filterwarnings("ignore")
from wtau import *
x=np.load(sys.argv[1]); R=retract((x[:27]+1j*x[27:]).reshape(9,3))
G=abs(R.conj()@R.T); print(np.round(G,3))
for tau in (0,1e-3,1e-2,5e-2,.1,.2): print(tau,w(R,tau))
P=projs(R); gaps=[]
for t in TR:
    C=P[t[0]]+W**2*P[t[1]]+W*P[t[2]]; u,s,vh=np.linalg.svd(C); ev=np.linalg.eigvals(u@vh)
    gaps.append((min(abs(ev[0]-ev[1]),abs(ev[0]-ev[2]),abs(ev[1]-ev[2])),s[-1],t))
gaps.sort(); 
for g in gaps[:16]: print(np.round(g[0],4),"%.1e"%g[1],g[2])
print("frame op eig",np.linalg.eigvalsh(P.sum(0)))
