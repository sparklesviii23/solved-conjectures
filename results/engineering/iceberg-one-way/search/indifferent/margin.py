import numpy as np,sys
from scipy.optimize import linprog
import scan, wegner as w0
def worst(p,al,fr,M=180,J=8):
    th=(np.arange(M)+.5)*2*np.pi/M; a,rho,F,G,d,s0,s=scan.functions(p,al,fr,th,J); D=np.c_[np.ones(M),F.real,F.imag,G]; best=(9,)
    for i in range(0,M//p+1,2):
        for w in list(range(2,40,3))+list(range(40,M//2+1,10)):
            sg=-np.ones(M); sg[(i+np.arange(w))%M]=1; t1,t2=i*2*np.pi/M,(i+w)*2*np.pi/M; P=abs(np.sin((th-t1)/2)*np.sin((th-t2)/2))
            z=linprog([0,0,0,0,-1.],np.r_[np.c_[-(sg/P)[:,None]*D,np.ones(M)],np.c_[D,np.zeros(M)],np.c_[-D,np.zeros(M)]],np.r_[np.zeros(M),np.ones(2*M)],bounds=[(None,None)]*5,method='highs')
            if z.status==0 and -z.fun<best[0]: best=(-z.fun,round(t1*p/2/np.pi,2),w*360/M)
    return rho,w0.curv(a,p),best
p,wh=int(sys.argv[1]),int(sys.argv[2]); al=w0.al0(p)[wh]
for fr in map(float,sys.argv[3:]):
    try: print(p,'e %.2f'%fr,'rho %.5f mincurv %.3f margin %.4f at t1 %.2f periods width %.0f deg'%((lambda r:(r[0],r[1])+r[2])(worst(p,al,fr))),flush=True)
    except Exception as e: print(p,fr,'fail',e)
