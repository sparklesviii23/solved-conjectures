from fit import *
def score(src,tag):
    d=np.load(src+'.npz');G=d['G'];val=d['val']
    c=np.load(tag+'.npz');args=c['args'];z=c['coef']
    out=[]
    for X in np.array_split(G,max(1,len(G)//2000)):
        out.extend(features(X,np.zeros_like(X[:,:3]),*args)[0]@z)
    gap=val-np.array(out)
    print(tag,'negative',sum(gap< -1.e-7),'lowest',min(gap),'quantile',np.quantile(gap,.01),flush=True)
    for k in np.argsort(gap)[:7]:print(k,round(gap[k],8),G[k].round(5),round(val[k],7))
    return gap
if __name__=="__main__":
    for tag in sys.argv[2:]:score(sys.argv[1],tag)
