from guard import *
from symmetric import make,feasible,minimize
def record(L,n):
    global coeff
    coeff,g,w=fit(L,n)
    return coeff,g,w
def directed(points):
    f=make(coeff)
    count=0
    visited=set()
    for x,y,r,b in points:
        if count<12:
            v=[[.22428,-1,.124062,.41640,.124062,0],[.60,-.23,.222,.31,-.069,-.087],[.45,0,.2,.3,-.05,-.08]][count] if count<3 else [max(.005,x),r,.21,.325,-.05,-.08]
            s=minimize(f,v,method="SLSQP",bounds=[(1.e-6,.637415),(-1,1),(.025,.75),(.001,.5),(-1,1),(-1,1)],constraints=[dict(type='ineq',fun=feasible)],options={'ftol':1.e-11,'maxiter':160})
            if min(feasible(s.x))> -1.e-7:
                t,d=s.x[:2];key=(round(t,5),round(d,5))
                if key not in visited:
                    visited.add(key)
                    print("symmetric",s.fun,key,flush=True)
                    yield (t,t,d,np.sqrt(1-d*d))
        count+=1
        yield x,y,r,b
        yield x,x,-1.,0.
        yield x,y,-1.,0.
        yield x,x,1.,0.
        yield x,y,1.,0.
        yield x,y,r,0.
        yield x,x,r,np.sqrt(1-r*r)
        yield x,0.,r,b
        yield .18+.14*x,.18+.14*y,-1.,0.
        yield .56+.12*x,.56+.12*y,-.44+.55*y,np.sqrt(1-(-.44+.55*y)**2)
if __name__=="__main__":
    cut.__globals__['ladder']=directed
    cut.__globals__['Minors']=checked
    cut.__globals__['fit']=record
    cut(*sys.argv[1:3],*map(int,sys.argv[3:]))
