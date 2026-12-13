from paths import *
import price
import inspect
def init():
    price.double=lambda p:np.sqrt(3*np.maximum(p[:,2],0))/2
    src=inspect.getsource(price.best).replace("s*np.exp(2j*np.pi*t/3)","s*(1 if a==1 else (-1)**t*np.sqrt(.75))")
    exec(src,price.__dict__)
    fit=Fit([4,6,8])
    fit.W=simple(fit.W,np.array(fit.rules))
    return fit
if __name__=="__main__":
    fit=init()
    for case in ("end","mid"):
        z=[]
        for x,y in [(0,.5),(.5,1.),(.5,.99),(.5,.9),(.45,.8),(.5,.75),(.4,.6),(.2,.6),(.4,.5),(.5,.5),(.1,.5),(.02,.5),(.01,.5),(.001,.5),(.03,.44),(.1,.35),(.25,.5),(.33333,.33333)]:
            if case=="mid" and(x+y>1 or x>y):continue
            v,items=fit.solve(point(case,x,y),1,15)
            print(case,x,y,round(v,8),len(fit.rules),flush=True)
