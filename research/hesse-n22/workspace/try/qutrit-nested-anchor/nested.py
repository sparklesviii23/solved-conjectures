"""Two-stage averaging through one distinguished contact. Numerical exchange."""
import itertools,os,sys
import numpy as np
from scipy import sparse
from time import perf_counter as clock
from kernel import features,charge,grid
from cone import make
import highspy as hi
from master import add
perms=list(itertools.permutations(range(3)))
def occ(i,j):return 2*i+(j-i-1)%3
def direct(r,b,i,j,p,q,D,extra=0):
    # contraction with A_i in the global twelve coordinates
    x=float(abs(r[i].conj()@r[j])**2)
    x=np.array(x)
    a=charge(p,q,1,1,x,0,D,extra)
    e=charge(p,q,1,1,x,1,D,extra)-a
    val=np.einsum('dab,ba->d',b[i],np.outer(r[j],r[j].conj())).real
    T=np.zeros((len(a),12));T[:,i*4]=a;T[:,i*4:i*4+4]+=e[:,None]*val
    return T
def layout(D,H,degree,M=False):
    d=9*(D+1)+2*(D+2)
    h=9*(H+1)+2*(H+2)
    return d,h,d+(2*h+int(M)*(H+2))*(degree+1)+3+int(M)
def form(r,b,F,f,i,j,k,p,q,a,D,H,degree,M=0,mode='weight'):
    d,h,l=layout(D,H,degree,bool(M));m=9*(H+1)
    T=np.eye(12)[::4];z=T[k]
    W=np.zeros((l+1,12))
    w=1-a;N=8
    for ii,jj,u,v in [(i,j,p,q),(j,i,q,p)]:
        W[:d]-=(9*u)*(9*v)*(direct(r,b,ii,jj,u,v,D)-a*F[occ(ii,jj)])
        B=[]
        for x,y,g,t in [(ii,k,u,a),(k,ii,a,u)]:
            fs=f[occ(x,y)]
            g0=direct(r,b,x,y,g,t,H)
            B.append(9*u*(9*v*fs-(9/(N-1))*g0))
        angle=abs(r[ii].conj()@r[k])**2
        if M:
            V=9*v*T[jj]-(9/(N-1))*(M*z-u*T[ii])
            B.append(np.stack([9*u*(2*angle-1)**l0*V for l0 in range(H+2)]))
        B=np.vstack(B);t0=d;u0=9*u-1
        for g in range(degree+1):
            W[t0:t0+len(B)]+=B*u0**g;t0+=len(B)
        y=np.einsum('dab,ba->d',b[k],np.outer(r[ii],r[ii].conj())).real
        W[t0]+=9*(u-w/N)*z
        W[t0+1]+=9*(u*angle-(1/3-a)/N)*z
        W[t0+2,k*4:k*4+4]+=9*u*y
        W[t0+2]-=9/(3*N)*z
        if M:W[t0+3]+=9*(u*T[ii]-M*z/N)
        W[-1]+=9*u*T[ii]
    return W
def feasible(r,i,j,k,p,q,a):
    c=np.array([p,q,a])
    v=r[[i,j,k]]
    return np.linalg.eigvalsh((v.conj().T*c)@v)[-1]<1/3+1.e-10
def weights(a,mode,N):
    top=a if mode=='weight' else 1/3
    bottom=max(0,1-a-7*top)
    if os.getenv('PP'):return np.array(list(map(float,os.getenv('PP').split(','))))
    return np.unique(np.round(np.r_[np.linspace(bottom,top,N),(1-a)/8],12))
def make_pool(a,G,N,D,H,degree,M,v,mode,seed=42):
    alpha=(1-v)/3
    rng=np.random.default_rng(seed)
    rays=list(grid(rng,int(os.getenv('RAND',0))))
    if G<len(rays):
        sel=np.sort(rng.choice(len(rays),G,replace=False))
        if os.getenv('FOCUS'):sel=np.unique(np.r_[sel,0:35,386:418])
    else:sel=range(len(rays))
    pp=weights(a,mode,N)
    pool=[];skips=0
    d,h,l=layout(D,H,degree,bool(M))
    for ix in sel:
        r=rays[ix]
        so,b=make(r,alpha=alpha)
        t=so.solve()
        if 'Solved' not in str(t.status):skips+=1;continue
        F=features(r,b,D,0);f=F if H==D else features(r,b,H,0)
        W=np.zeros((1,l+1,12));W[0,:d]=F.sum(0)
        if os.getenv('SLACK'):W[0,-1]=np.eye(12)[::4].sum(0)
        data=[np.array(t.x[:12])]
        for l0 in range(int(os.getenv('SEED',1))):
            so.update(q=np.r_[rng.normal(size=12),np.zeros(10)])
            y=so.solve()
            if 'Solved' in str(y.status):data.append(y.x[:12])
        if mode=='weight' and not M:
            pool.append((so,W,ix,[-1],data))
        else:pool.append((so,W,ix,[-1],data))
        for k in range(3):
            i=(k+1)%3;j=(k+2)%3
            if mode!='weight' or M:
                low=float(os.getenv('LOW',1 if mode!='weight' else .1))
                high=float(os.getenv('HIGH',1/alpha-2))
                bounds=[(1,1) if z==k else (low,high) for z in range(3)]
                so1,_=make(r,alpha=alpha,bounds=bounds)
                res=so1.solve()
                if 'Solved' not in str(res.status):continue
                data1=[np.array(res.x[:12])]
            else:so1=so;data1=data
            pairs=[(p,q) for p in pp for q in pp if p+q+a<=1+1.e-10 and 1-a-p-q<=6*(a if mode=='weight' else 1/3)+1e-10 and feasible(r,i,j,k,p,q,a)]
            if not pairs:continue
            R=np.stack([form(r,b,F,f,i,j,k,p,q,a,D,H,degree,M,mode) for p,q in pairs])
            pool.append((so1,R,ix,[(k,p,q) for p,q in pairs],data1))
    print('pool',len(pool),sum(len(w) for _,w,*_ in pool),'skipped',skips,'grid',pp,'dimensions',d,h,l,flush=True)
    return pool
def run(a,G,N,loops,D=2,H=1,degree=1,M=0,v=.75,mode='weight'):
    t0=clock()
    pool=make_pool(a,G,N,D,H,degree,M,v,mode)
    d,h,l=layout(D,H,degree,bool(M))
    lp=hi.Highs()
    for k,t in dict(output_flag=False,threads=1,primal_feasibility_tolerance=1e-8,dual_feasibility_tolerance=1e-8).items():lp.setOptionValue(k,t)
    lp.addCols(l+1,np.r_[np.zeros(l),-1.],np.full(l+1,-1.),np.full(l+1,1.),0,[],[],[])
    known=[]
    for so,R,ix,names,data in pool:
        known.append(list(data))
        for t in data:add(lp,R@t)
    print('init time',round(clock()-t0,2),lp.getNumRow(),flush=True)
    for it in range(loops):
        lp.run()
        assert lp.getModelStatus()==hi.HighsModelStatus.kOptimal,lp.getModelStatus()
        z=np.array(lp.getSolution().col_value)
        print(it,'margin %.8g rows %d time %.2f'%(z[-1],lp.getNumRow(),clock()-t0),end=' ',flush=True)
        if os.getenv('SAVE'):np.savez(os.getenv('SAVE'),z=z,a=a,M=M,D=D,H=H,degree=degree,v=v,mode=mode)
        if z[-1]<1e-7:print('blocked',flush=True);break
        worst=0.;cuts=[];ns=0
        for r0,(so,R,ix,names,_) in enumerate(pool):
            T=np.einsum('a,bac->bc',z,R)
            vals=np.stack(known[r0])@T.T
            score=vals.max(0)
            order=np.argsort(-score)
            if 'ALL' not in os.environ:
                order=order[:int(os.getenv('LIMIT',1))]
                if os.getenv('CYCLE'):
                    extra=[(it*q0+t0_+r0)%len(T) for q0 in [int(os.getenv('CYCLE'))] for t0_ in range(q0)]
                    order=np.unique(np.r_[order,extra])
            if os.getenv('CAP') and len(cuts)>int(os.getenv('CAP')):continue
            for u in order:
                t=T[u];scale=max(1e-6,max(abs(t)))
                so.update(q=np.r_[-t/scale,np.zeros(10)])
                w=so.solve()
                if 'Solved' not in str(w.status):continue
                ns+=1;value=-scale*w.obj_val
                worst=max(worst,value)
                if value>1.e-7:
                    h0=np.array(w.x[:12])
                    known[r0].append(h0)
                    vals=T@h0
                    sel=np.flatnonzero(vals>1.e-7)
                    if len(sel)>3:sel=np.argsort(-vals)[:3]
                    cuts.extend(R[sel]@h0)
        print('max trip',worst,len(cuts),'solves',ns,'time',round(clock()-t0,2),flush=True)
        if not len(cuts):break
        add(lp,np.stack(cuts))
if __name__=='__main__':run(float(sys.argv[1]),*map(int,sys.argv[2:8]),*map(float,sys.argv[8:10]),*sys.argv[10:])
