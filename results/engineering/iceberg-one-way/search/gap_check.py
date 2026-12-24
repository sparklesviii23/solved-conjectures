"""Separate check of search/gap.cpp: smallest first-harmonic factor by polygon clipping and bisection on the cut.  usage: python3 gap_check.py < output_of_gap"""
import numpy as np, re, sys
def am(P):
    x,y=P.T; X,Y=np.roll(x,-1),np.roll(y,-1); c=x*Y-X*y; A=c.sum()/2; return A,np.array([((x+X)*c).sum(),((y+Y)*c).sum()])/6
def cut(P,v,s):
    h=P@v-s; o=[]
    for i in range(len(P)):
        j=(i+1)%len(P)
        if h[i]>=0:o.append(P[i])
        if h[i]*h[j]<0:o.append(P[i]+(P[j]-P[i])*h[i]/(h[i]-h[j]))
    return np.array(o)
def V(P,rho,th):
    A,M=am(P); P=P-M/A; out=[]
    for t in th:
        v=np.array([np.cos(t),np.sin(t)]); lo,hi=(P@v).min(),(P@v).max()
        for _ in range(48):
            s=(lo+hi)/2; Q=cut(P,v,s); a=am(Q)[0] if len(Q)>2 else 0
            if a>rho*A: lo=s
            else: hi=s
        out.append(am(cut(P,v,lo))[1]@v)
    return np.array(out)
def lam(P,rho,M=720):
    th=2*np.pi*np.arange(M)/M; f=np.fft.rfft(V(P,rho,th)); g=f.copy(); g[1]=0; b=f.copy(); b[2:]=0; b[0]=0
    k=1j*np.arange(len(f)); d0=np.fft.irfft(k*g,M); d1=np.fft.irfft(k*b,M)
    n=lambda x:(np.sign(d0+x*d1)!=np.roll(np.sign(d0+x*d1),1)).sum()
    x=np.geomspace(.2,300,3000); return next((q for q in x if n(q)<=2),np.inf)
if __name__=='__main__':
    # input: output lines of search/gap.cpp on stdin; the line with the smallest factor is evaluated again
    l=min(sys.stdin,key=lambda z:float(z.split()[0])); t=re.findall(r'-?\d+\.\d+,-?\d+\.\d+',l.split('|')[1]); P=np.array([[float(z) for z in q.split(',')] for q in t])
    rho=float(l.split('rho')[1].split()[0]); a,b=float(l.split()[0]),lam(P,rho)
    print(('PASS' if a>1 and b>1 and abs(b/a-1)<.01 else 'FAIL')+' gap search (numerical, 8 s): density %.2f, smallest factor %.3f, separate program %.3f'%(rho,a,b))
