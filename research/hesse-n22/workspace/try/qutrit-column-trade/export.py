from fractions import Fraction as Q
import numpy as np,json,sys
def pack(prefix,out,v,h):
    r=np.load(prefix+'.npz');assert abs(float(Q(v))-float(r['v']))<1e-12
    z=[round(i*10**6) for i in r['z']]
    mats=[np.rint(r['M'+str(j)].T*10**6).astype(int).tolist() for j in range(6)]
    print(out,v,h,z)
    with open(out,'w') as f:json.dump([v,h,z,mats],f,separators=(',',':'))
if __name__=='__main__':pack(*sys.argv[1:])
