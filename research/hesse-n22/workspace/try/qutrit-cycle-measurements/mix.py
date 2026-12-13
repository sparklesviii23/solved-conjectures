from demo import *
from scipy.spatial.transform import Rotation
def frommat(W):
    D=W**2
    i=np.arange(3)
    return extract(D,np.sqrt(D[:,i,i]*D[:,i,(i+1)%3])*np.cos(np.pi/9))
def sym(n):
    v=np.ones(3)/np.sqrt(3)
    A=Rotation.from_rotvec(np.linspace(0,2*np.pi/3,n+1)[:,None]*v)
    B=A.as_matrix()
    return frommat(B)
def random(n):
    return frommat(Rotation.random(n,random_state=10).as_matrix())
if __name__=="__main__":
    C=np.vstack([random(3000),sym(80),library(24)])
    for x in [[a]*3 for a in np.arange(0.,.51,.05)]+[[.4,.4,.6],[.4,.5,.6],[.2,.3,.7],[.2,.2,.9],[.1,.9,.5],[.5,.5,0],[.5,.25,0],[0,0,.7],[1,1,0]]:
        print(np.round(x,4),solve(C,x)[0])
