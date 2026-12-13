from sweep import *
def grow(x):
    d,n,nu=x
    tag='h%03d_%02d'%(round(d*1000),round(nu*1000))
    with open(tag+'.log','w',buffering=1)as fp,redirect_stdout(fp):
        extras=[]
        for name in ['six35','s25','s30','s35']:
            t=np.load(name+'-fresh.npz')
            extras.extend(t['rows'][np.argsort(t['vals'])[:42]])
        compute(tag,d,n,nu,38,3,7,3158,0,np.unique(extras,axis=0))
    a=np.load(tag+'.npz')
    if a['gap']<=1.e-7:return tag,'collapsed',float(a['gap'])
    with open(tag+'-fresh.log','w',buffering=1)as fp,redirect_stdout(fp):
        stress(tag,10,34830,2,43)
    y=np.load(tag+'-fresh.npz')
    return tag,float(a['gap']),int(sum(y['vals']<-1.e-7)),len(y['vals']),min(y['vals'])
if __name__=="__main__":
    jobs=[(.25,6,0.),(.275,6,0.),(.49,9,.03),(.225,6,0.),(.30,6,0.),(.48,9,.03),(.475,9,.01),(.49,9,.003),(.49,9,.001)]
    if 'resume' in sys.argv:jobs=[j for j in jobs if (j[0],j[-1])in {(.30,0.),(.48,.03),(.49,.003)}]
    with ProcessPoolExecutor(int(sys.argv[1]))as ex:
        for x in ex.map(grow,jobs):print(*x,flush=True)
