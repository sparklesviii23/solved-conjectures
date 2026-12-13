from fit import dual3
import proof
import numpy as np,json
def make(case):
    L=[]
    for (i,j,z),D,d,(anchor,_),(A,s),(B,r) in proof.systems(case):
        if i==0:continue
        g=np.sqrt(np.array(D,float))
        def unpack(U):
            a,b,c,x,y,z,u,v=map(float,U)
            x+=1j*d**.5*u
            y+=1j*d**.5*v
            return np.array([[a,x,y],[x.conjugate(),b,z],[y.conjugate(),z,c]])/g[:,None]/g
        C=np.stack([unpack(X)for X in [anchor,A,B]])
        Y,h=dual3(C)
        eig=np.linalg.eigvalsh(C-Y-h[:,None,None]*np.eye(3))
        print(i,j,z,"lower",round(h.sum(),9),"slack",eig.min())
        L.append([np.rint(Y*g[:,None]*g*1.e10).astype(int).tolist(),(np.rint(h*1.e10)-4000).astype(int).tolist()])
    return L
if __name__=="__main__":
    with open("duals.json","w")as f:json.dump(list(map(make,proof.cases)),f);f.write("\n")
