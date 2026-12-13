from adaptive import *
def extend(src,dst,n,w,hn,loops,seed):
    d=np.load(src+'.npz')
    args=np.array([6,n,hn,1,w])
    free=features(d['rows'][:1],*args)[1]
    out={k:d[k] for k in d.files}
    out['free']=free;out['args']=args
    np.savez(dst+'-input.npz',**out)
    np.savez(dst+'-extra.npz',rows=np.empty((0,8)),cost=np.empty((0,12)),vals=np.empty(0))
    adaptive(dst+'-input',dst+'-extra',dst,9,loops,seed,'physical',.000001)
if __name__=="__main__":extend(*sys.argv[1:3],*map(int,sys.argv[3:]))
