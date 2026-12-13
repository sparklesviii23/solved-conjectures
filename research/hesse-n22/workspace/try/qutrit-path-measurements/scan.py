from price import *
from regions import vertices,envelope
import json,sys,time
coarse=[800,1500,2000,2600,3400,4400,5300,6000,6500,6800,7000,7100,7200,7400,7700,8100,8600,9200,10000,11000,12200,14000,16400,20000,24000,30000,40000,60000,100000]
def scan(seq,goal,steps,out):
    start=time.perf_counter()
    fit=Fit([6,8])
    data={'roots':seq}
    for case in ['end','mid']:
        V=vertices(case,seq)
        low=[];cand=[]
        for i,(x,y) in enumerate(V):
            p=envelope(case,seq,x,y)
            v,items=fit.solve(list(map(float,p)),goal+1.e-7,steps)
            cand.append(items)
            low.append((round(v,9),round(float(x),8),round(float(y),8)))
            if v<goal:print('miss',case,low[-1],len(fit.rules),flush=True)
            if (i+1)%200==0:print('step',case,i+1,len(V),min(low),len(fit.rules),time.perf_counter()-start,flush=True)
        print('finished',case,len(V),len(fit.rules),sorted(low)[:6],time.perf_counter()-start,flush=True)
        data[case]=cand
    with open(out+'.json','w') as f:json.dump(data,f,separators=(',',':'));f.write('\n')
if __name__=="__main__":scan(coarse,float(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
