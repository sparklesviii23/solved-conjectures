from experiment import *
from master import Program
from polygon import polygon
class Test(Edges):
    def __init__(self,N,lo,v,mode=0,nx=23):
        R=3/(1-v)-2
        pp=np.linspace(1/(3*N),1/3,N)
        if mode&1:pp=np.r_[.00003,pp]
        ss=np.unique(np.r_[np.geomspace(lo,lo*R,N+1),1.])
        g=polygon(Grid(nx,pp,ss,lo=lo,v=v))
        i,j=g.i,g.j;P,S=g.p,g.s
        p,q=P[i,None],P[j,None];s,t=S[i,None],S[j,None]
        if mode&2:
            l,h=np.maximum(.00001,p-1/(3*N)),np.maximum(.00001,q-1/(3*N))
            g.x=np.minimum(1,np.maximum(0,(1-3*l)*(1-3*h))/(9*l*h))*np.linspace(0,1,nx)[None]
            polygon(g)
        x=g.x;u=1-x
        r=R**(1/N) if mode&4 else 1.
        sl,sh=np.maximum(lo,s/r),np.minimum(R*lo,s*r)
        tl,th=np.maximum(lo,t/r),np.minimum(R*lo,t*r)
        if mode&8:
            al=(1-v)/3
            c1=1-2*al-al*tl/sh;c2=1-2*al-al*sl/th
            y=np.minimum(u,c1-c1**2/(c1+c2*th/sl)*x)
            z=np.minimum(u,c2-c2**2/(c2+c1*sh/tl)*x)
            r0=np.minimum(np.minimum(sl/th,tl/sh),1.)
            cap=(1+r0)*v*np.sqrt(u)+(1-r0)*u
            g.y=np.stack([x*0,y,x*0,y,np.minimum(y,cap-z)])
            g.z=np.stack([x*0,x*0,z,np.minimum(z,cap-y),z])
        if mode&16:
            k1=np.maximum(0,(sl-th)/(sl+th))
            k2=np.maximum(0,(tl-sh)/(tl+sh))
            d1=1-np.sqrt(1-k1*k1);d2=1-np.sqrt(1-k2*k2)
            gx=x*.5*((k1-np.sqrt(u)*d1)*sl-(k2+np.sqrt(u)*d2)*sh)
            gy=x*.5*((k2-np.sqrt(u)*d2)*tl-(k1+np.sqrt(u)*d1)*th)
            g.Q=(1-np.sqrt(u))*.5*(s*g.y+t*g.z)-gx*g.y-gy*g.z
        elif mode&8:
            k=(s-t)/(s+t);d=1-np.sqrt(1-k*k)
            g.Q=(1-np.sqrt(u))*.5*(s*g.y+t*g.z)-x*.5*(k*(s*g.y-t*g.z)-d*np.sqrt(u)*(s*g.y+t*g.z))
        Program.__init__(self,g,1,2,0,radius=200,count=False)
        if mode&32:
            y=np.zeros((g.n,self.l))
            for k,(p0,s0) in enumerate(zip(P,S)):
                ii=np.flatnonzero((P==p0)&(S>s0))
                if len(ii):
                    y[k,self.m+6*k+5]=1;y[k,self.m+6*ii[0]+5]=-1
            from master import add
            add(self.a,y);self.tags+=[('order',i) for i in range(len(y))]
def inspect(src,N,nx,modes):
    f=np.load(src)
    t0=now()
    for mode in modes:
        e=Test(N,float(f['lo']),float(f['v']),mode,nx)
        z,c,mx,k=e.cost(f['t'])
        print(mode,'grid',N,nx,'lp',z[-1],'gap',mx,'it',k,'time',round(now()-t0,2),'tail',z[-4:],flush=True)
        if 'INSPECT' in os.environ:
            g=e.g
            print('active labels',np.round([[g.p[i],g.s[i],w] for (tag,i),w in [(a,b) for a,b in e.support() if a[0]=='node']][:12],5),flush=True)
            out=[]
            for tag,w in e.support():
                if tag[0]=='pair':
                    _,h,r,k=tag;i,j=g.i[r],g.j[r]
                    out.append([w,g.p[i],g.p[j],g.s[i],g.s[j],g.x[r,k],g.y[h,r,k],g.z[h,r,k]])
            print(np.round(out[:15],4),flush=True)
if __name__=='__main__':inspect(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),list(map(int,sys.argv[4:])))
