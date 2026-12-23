"""weaker question at the sections that float in every orientation: can V-d be >0 on a half circle and <0 on the other half?  excluded iff some u.f+c g (zero mean) is >0 on that half circle and <0 on the other."""
import numpy as np,sys
from scipy.optimize import linprog
import scan, wegner as w0
p,wh=int(sys.argv[1]),int(sys.argv[2]); M=360; th=(np.arange(M)+.5)*2*np.pi/M
for fr in map(float,sys.argv[3:]):
    a,rho,F,G,d,s0,s=scan.functions(p,w0.al0(p)[wh],fr,th,8); D_=lambda y:np.fft.ifft(1j*np.fft.fftfreq(M,1/M)*np.fft.fft(y)); f=D_(F); g=D_(G).real; res=[]
    for i in range(0,M//p+1,2):
        t0=th[i]-np.pi/M; P=np.sin(th-t0); sg=np.sign(P); P=abs(P); D=np.c_[f.real,f.imag,g]
        z=linprog([0,0,0,-1.],np.r_[np.c_[-(sg/P)[:,None]*D,np.ones(M)],np.c_[D,np.zeros(M)],np.c_[-D,np.zeros(M)]],np.r_[np.zeros(M),np.ones(2*M)],bounds=[(None,None)]*4,method='highs'); res.append(-z.fun)
    print(p,'rho %.3f e %.2f'%(rho,fr),'obstruction margin min %.4f max %.4f'%(min(res),max(res)),flush=True)
