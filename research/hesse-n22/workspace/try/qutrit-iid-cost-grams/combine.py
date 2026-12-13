from refine import *
def combine(src,batch,dst,count):
    d=dict(np.load(src+".npz"));f=np.load(batch+".npz")
    q=len(d["rows"]);i=np.argsort(f["vals"])[:count]
    d['rows']=np.vstack([d['rows'],f["rows"][i]])
    act=np.unique(np.r_[np.flatnonzero(d['weights']>1.e-10),np.arange(max(0,len(d['idx'])-350),len(d['idx']))])
    d['cost']=np.vstack([d['cost'][act],f["cost"][i]])
    d['idx']=np.r_[d['idx'][act],q+np.arange(len(i))]
    d['weights']=np.zeros(len(d["idx"]))
    np.savez(dst+".npz",**d)
if __name__=="__main__":combine(*sys.argv[1:4],int(sys.argv[4]))
