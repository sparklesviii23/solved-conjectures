from sweep import *
def row(i,v,y):
    if i==0:return [7/16-1.e-9,*y]
    return [y[0],y[0],*y[1:]]
def run(args):
    i,v,W=args
    region=('outer','high')[i]
    seeds=[(.4476,.3947,.78971),(.4553,.315,.771)]
    def val(x):
        return score(v,-1,row(i,v,x),region,W)
    y0=np.array(seeds[i])
    S=np.tile(y0,(4,1));S[1:]+=np.diag([.0008,.002,.001])
    res=minimize(val,y0,method='Nelder-Mead',options={'initial_simplex':S,'maxiter':52,'xatol':3.e-6,'fatol':5.e-9})
    return region,v,W,res.fun,res.x
if __name__=="__main__":
    with ProcessPoolExecutor(int(sys.argv[1]))as ex:
        for x in ex.map(run,[(i,v,500)for v in (.7933,.79335,.79337,.79338,.7934)for i in [0,1]]):
            print(*x,flush=True)
