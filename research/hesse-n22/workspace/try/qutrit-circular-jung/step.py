from simple import *
from actions import single
def upgrade(T,e,c):
    B=T.copy()
    for g in [0,1]:
       p=T[1+3*g:4+3*g][::(1-2*g)]
       sel=abs(p.sum(axis=0)-2)<1.e-6
       s=p[:,sel];a=np.sqrt((1-s[0])*(1-s[1]));b=np.sqrt(1-s[2])
       B[7+g,sel]=b*(np.sqrt(3)/2+c*e*(a>=e*b))
    return B
if __name__=="__main__":
    u=init()
    targetcases=[('end',.5,1.),('mid',.001,.4),('end',.4,.999)]
    for tc in targetcases:u.solve(point(*tc),1,15)
    for g in [0,1]:
     v=np.array([[a,b,1-a-b]for a in np.linspace(.035,.18,21) for b in np.linspace(.001,.12,24)]);v=v[:,::(1-2*g)]
     C=np.vstack([np.ones(len(v)),(1-v).T,v.T,np.sqrt(3*v[:,2])/2,single(v[:,::-1])]) if g==0 else np.vstack([np.ones(len(v)),v.T,(1-v).T,single(v),np.sqrt(3*v[:,0])/2])
     u.W=np.c_[u.W,C]
     u.rules.extend([None]*len(v))
    T=u.W.copy()
    for e in [0,.03,.045,.055,.065,.08,.1,.125,.15]:
     for coeff in [.39,.42]:
        u.W=upgrade(T,e,coeff)
        print(e,coeff,[round(u.solve(point(*t))[0],6)for t in targetcases])
