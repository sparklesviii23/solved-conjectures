from loss import *
def check(x):
    for v in [.79313,.79318,.79320,.79322,.79325,.79328,.79330,.79335,.7934,.79345,.7935]:
        rows=[]
        for W in [100,350,500,1300,5000]:
            h=score(v,-1,x,'high',W)
            rows.append(h)
        y=opt(v,-1,x,'high',1.e-7)
        print(v,'relaxed',np.round(rows,7),'best',round(max(rows),9),'direct',round(y,9),flush=True)
if __name__=="__main__":
    for x in [[.45546671,.45546671,.31719428,.77065287],[.45550447,.45550447,.31767562,.77047019]]:
        print(x,flush=True)
        check(x)
