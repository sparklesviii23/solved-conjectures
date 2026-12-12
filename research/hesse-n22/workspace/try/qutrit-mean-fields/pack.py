from verify_extra import *
import pack4,numpy as np,os
if __name__=='__main__':
    src,path,v,m,a,b,c=sys.argv[1:]
    f=np.load(src)
    params=(2,1,(1-float(v))/3,float(m),int(a),int(b),int(c),2)
    np.savez(path+'.npz',params=params,x=f['x'],z=f['z'])
    pack4.pack(path+'.npz',path,2**45)
