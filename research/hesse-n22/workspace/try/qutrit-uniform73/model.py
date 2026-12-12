from edge73 import *
def optimize(D,v,l,h,N,L,loops):
    R=3/(1-v)-2
    P=Gram(D,[(1,R)],2,0,(1-v)/3)
    P.cuts=[8/3*charge(1/9,1/9,1,1,np.array(.25),.375,2,0)]
    if os.getenv('PRE'):P.cuts.extend(np.load(os.getenv('PRE'))['cuts'][1:])
    e=LP(N,L,v,l,h,normalized='NORM' in os.environ,nx=int(os.getenv('NX',25)),K=float(os.getenv('K',1)))
    best=-1e30;t0=now()
    for it in range(loops):
        t,u,x=P.solve(radius=float(os.getenv('RAD',100)))
        if u<1e-7:print('blocked',flush=True);break
        z,c,mx,k=e.cost(t)
        val=z[-1]-3*max(mx,0)
        print('it',it,'lp %.8g cut %.8g gap %.3g iter %d total %.3g'%(z[-1],t@c,mx,k,now()-t0),flush=True)
        if val>best:
            best=val
            np.savez(os.getenv('SAVE','trial'),t=t,u=u,x=x,cuts=P.cuts,v=v,lo=l,D=D,margin=val,N=N,L=L,z=z)
        P.cuts.append(c)
        if u-val<1e-6 or val>float(os.getenv('TARGET',1e-4)):break
if __name__=='__main__':optimize(int(sys.argv[1]),*map(float,sys.argv[2:5]),*map(int,sys.argv[5:8]))
