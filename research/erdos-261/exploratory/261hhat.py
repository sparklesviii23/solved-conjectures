import numpy as np
for j in range(1,14):
 N=1<<j
 D=np.zeros(N,dtype=np.int64)
 for i in range(1,N):D[i]=D[i-1]+2*(i&-i)-2
 X=np.arange(N,dtype=np.int64)
 h=np.zeros(N)
 for c in range(0,N,2):
  y=(D-c*X)&(N-1)
  h[c]=np.dot(np.bincount(y[::2],minlength=N),np.bincount(y[1::2],minlength=N))*2/N
 f=np.abs(np.fft.fft(h)[1::2])/N
 print(j,round(np.linalg.norm(f)**2,5),round(f.max(),7),round(f[0]*2**(j/2),5),round(f.max()*2**(j/2),5),round(h.max(),4),np.argmax(f)*2+1)
