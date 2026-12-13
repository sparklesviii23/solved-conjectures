from game import *
def shape(a,u,k=3):
    v=(3-a-2*u)/k
    x=(1-a)/(2*u)
    y=1-1/(k*v)
    w=np.exp(2j*np.pi/k)
    assert 0<y<1 and 0<x<1
    r=np.array([[1,0,0],[x**.5,(1-x)**.5,0],[x**.5,-(1-x)**.5,0]]+
        [[0,y**.5,w**j*(1-y)**.5] for j in range(k)])
    q=np.array([a,u,u]+[v]*k)
    assert np.linalg.norm(np.einsum("i,ijk->jk",q,P(r))-I)<1.e-12
    return r,q
if __name__=="__main__":
    for a in [.5,.515,.525,.53,.535,.54,.545,.55,.56,.575,.6,.65,.7,.8]:
        choices=[]
        for u in np.linspace((3-4*a)/2,min(a,(2-a)/2-.001),7):
            if 2*u<=1-a:continue
            r,q=shape(a,u)
            x=game(r,[0])[0][-1]
            choices.append((round(float(x),8),round(float(u),6)))
        print(a,min(choices),max(choices),flush=True)
