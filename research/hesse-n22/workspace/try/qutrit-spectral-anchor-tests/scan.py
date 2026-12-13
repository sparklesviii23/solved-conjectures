from symmetric import *
def scan(job):
    mode,lo,hi,cap,heavy=job
    def best(a,u):
        return max([symmetric(a,u,lo,hi,cap,mode,g,guard=.0003)for g in [1,-1]],key=lambda t:t[0])
    def f(z):
        a,u=z;v=(3-a-2*u)/3
        if not(.145<=a<=.65 and .33<=u<=.9 and 1/3+.0003<=v<.635 and 0<(1-a)/(2*u)<.637):return 10
        if heavy and max(u,v)+.0001>a:return 5
        return -best(a,u)[0]
    from scipy.optimize import minimize
    vals=[]
    for z in [(.53,.524),(.48,.598),(.31,.842),(.27,.862),(.38,.655),(.613,.4612)]:
        if f(z)>1:continue
        so=minimize(f,z,method='Nelder-Mead',options={'xatol':2.e-4,'maxiter':45})
        vals.append((so.fun,so.x))
    m,z=min(vals,key=lambda t:t[0])
    return job,round(-m,6),np.round(z,5),np.round(best(*z)[1],5)
if __name__=="__main__":
    from concurrent.futures import ProcessPoolExecutor
    opts=[(e,lo,hi,cap,h)for e in ['both','trace','eig']for lo,hi,cap,h in [(0,0,None,1),(0,.75,None,0),(.72,1.1,None,0),(1.08,1.7,None,0),(1.5,2.4,None,0),(2.,2.,None,1)]]
    opts.extend([('both',0,0,t,0)for t in [.7,.75,.8,.825,.85]])
    with ProcessPoolExecutor(2)as pool:
        for ans in pool.map(scan,opts):print(*ans,flush=True)
