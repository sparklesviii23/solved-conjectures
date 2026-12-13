from color import *
import color
def run(fn,m,order):
    z=np.load(fn+'.npz')['z']
    rows=geometry(m,219)
    start=time.perf_counter();best=[]
    for i,(j,k,l) in enumerate(product(range(len(rows)),range(2),range(2))):
        color.L1=color.bands[k];color.L2=color.bands[l]
        r=rows[j]
        obj=z@prepare(r,k,l,order)
        A=Oracle(r).extreme(obj)
        if A is not None:best.append((obj@A,j,k,l))
        if (i+1)%400==0:print('step',i+1,'best',min(best),'time',time.perf_counter()-start,flush=True)
    print('violations',len([x for x in best if x[0]<0]),'out of',len(best),flush=True)
    for v,j,k,l in sorted(best)[:5]:print(v,rows[j],k,l)
if __name__=="__main__":
    color.mua,color.mub,color.mux,mi,ma,threshold=map(float,sys.argv[1:7])
    color.bands=[(mi,threshold),(threshold,ma)]
    run(sys.argv[9],int(sys.argv[7]),int(sys.argv[8]))
