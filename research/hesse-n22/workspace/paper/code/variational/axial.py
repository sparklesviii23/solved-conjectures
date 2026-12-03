"""Primal proposals on the axial sharp-flag stratum. Only the certificate is used for bounds."""
from landscape import *
import gzip
from fractions import Fraction as F
p=Path(__file__).resolve().parent
def encode(x):return np.rint(np.stack((x.real,x.imag),axis=-1)*10**10).astype(int).tolist()
def run():
    solve=setup(5,False,True);data=[]
    for k in range(1,79):
        s=F(12*k,13*78);z=np.sqrt(1-float(s))
        f=np.zeros((5,3),complex);f[0,0]=np.sqrt(float(s));f[-1,-1]=1
        f[1:4,0]=z/np.sqrt(3);f[1:4,1]=np.exp(2j*np.pi*np.arange(3)/3)/np.sqrt(3)
        v,W,atoms=solve(f)
        data.append(dict(k=k,v=round(v*10**10),primal=[[ix,round(w*1e10),[encode(a) for a in aa]] for ix,w,aa in atoms]))
    (p/'axial.gz').write_bytes(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__':run()
