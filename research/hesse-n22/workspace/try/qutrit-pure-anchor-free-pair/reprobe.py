from blocks import *
from stress import probes
def go(opt,b,seed,tag):
    seq=list(probes(b,seed))
    t0=time.perf_counter()
    good=[];inf=0;err=0;neg=0;low=1.e6
    for i,r in enumerate(seq):
        v,X,_=solve(r,opt)
        if X is None:
            inf+=int(v=="inf");err+=int(v!="inf")
        else:
            good.append((v,r,X))
            if v<0:neg+=1
            if v<low or v<0:
                low=min(v,low)
                print("case",i,"score",v,"row",r.round(7),flush=True)
        if (i+1)%64==0:print("seen",i+1,"kept",len(good),"inf",inf,"skipped",err,"negative",neg,"min",low,"time",time.perf_counter()-t0,flush=True)
    v,r,x=zip(*good)
    np.savez(tag+'.npz',vals=v,rows=r,X=x)
if __name__=="__main__":go(sys.argv[1],*map(int,sys.argv[2:4]),sys.argv[4])
