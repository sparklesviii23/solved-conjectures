from family import *
from scipy.optimize import minimize_scalar
for a in [.5,.55,.57,.58,.59,.6,.61,.62,.65,.7,.8,.82,.84,.86,.88,.90,.92,.95,.98,.99]:
    lo=max((3-4*a)/2,.5001*(1-a))
    hi=min(a,(2-a)/2-.0001)
    def f(u):
        r,w=shape(a,u)
        return game(r,[0])[0][-1]
    if hi>lo:
        grid=np.linspace(lo,hi,14)
        vals=np.array([f(t) for t in grid])
        k0=int(vals.argmax())
        L=grid[max(0,k0-1)]
        H=grid[min(13,k0+1)]
        opt=minimize_scalar(lambda t:-f(t),bounds=(L,H),method='bounded',options=dict(xatol=5.e-6))
        val,t=max((vals[k0],grid[k0]),(-opt.fun,opt.x))
    else:val,t=f(lo),lo
    print(a,round(t,7),round(val,8),flush=True)
