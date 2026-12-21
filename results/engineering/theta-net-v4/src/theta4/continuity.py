# (c) 2026 Vlad-Andrei Pomirleanu
"""Decode the registered training prefixes without touching held-out assignments."""
import hashlib,pickle,io,struct
from pathlib import Path
import numpy as np
from theta4.geometry import *
from theta4.chirality import calibrate,contour_prior
from limits import ROOT
from custody import sha
from seal import require_test

ARCHIVE=ROOT.parent/('kbc-'+'neur'+'ips-eval')/'data/jobs'
PINS={'R1':'15578b15dee9df7f7d86ec53f9f24281424d71d34c4127a74161ec6b231e6d40',
      'R2':'cd4028c52079bbcd8b2b344cc81f7807eb6f29a6ed473ec20d72f5cabe1aa1e0'}
def records(task,split):
    if split=='test':require_test()
    path=ARCHIVE/(task+'.pkl')
    if sha(path)!=PINS[task]:raise ValueError("Continuity checksum")
    with path.open('rb') as f:
        if split=='test':return pickle.load(f)[split]
        if task=='R1':
            offset,end=18326114,18330901
            b=bytearray(f.read(end))
            if b[offset]!=149:raise ValueError('Linear-chain prefix')
            struct.pack_into('<Q',b,offset+1,end-offset-7)
            part=pickle.loads(b+b'u.')
        else:
            f.seek(10210706);body=f.read()
            if not body.startswith(b'\x8c\x03val'):raise ValueError("Molecular offset")
            reader=pickle._Unpickler(io.BytesIO(b'\x80\x04}('+body))
            reader.memo=dict.fromkeys(range(15532))
            reader.memo.update({4:'N',5:'feats',8:np._core.multiarray._reconstruct,11:np.ndarray,13:b'b',21:np.dtype('<f4'),
                                26:'M',33:'X',40:'chords',47:np.dtype('<i8'),51:'matching',58:np.dtype('<i8'),62:'id'})
            part=reader.load()
    if set(part)!={'train','val'}:raise ValueError("Development split")
    return part[split]

def chemical(e):
    x=vec(e['feats']);n=len(x)
    a,b=ids(e['chords']).T
    adj=np.zeros((n,n),'i');adj[a,b]=adj[b,a]=1
    return x,adj
def atom_descriptors(x,adj):
    species=x[:,:5].argmax(1)
    count=adj.sum(1)
    atom=np.eye(5)[species];degree=np.eye(5)[np.clip(count,0,4)]
    inner=adj@atom
    strength=x[:,10:15].astype(float)*4.
    order=(strength/np.maximum(inner,1.))[:,species]
    codes=8*species+count
    level=np.rint(2*np.minimum(order,order.T)).clip(0,7).astype(int)
    i,j=np.nonzero(np.triu(adj,1))
    a,b=np.minimum(codes[i],codes[j]),np.maximum(codes[i],codes[j])
    key=(a*64+b)*8+level[i,j]
    adj2=adj@adj;adj3=adj2@adj;adj4=adj2@adj2
    rings=np.column_stack(((adj2[i,j]>0),(adj3[i,j]>count[i]+count[j]-1),adj4[i,j]>0))
    second=adj@inner-count[:,None]*atom
    degree2=adj@degree
    def side(u,v):
        return np.column_stack((inner[u]-atom[v],degree2[u]-degree[v],second[u]-(inner[v]-atom[u]),
              strength[u]-inner[u],(count[u]==3)&(species[u]==1),degree[u],second[u]@np.arange(5)*.1))
    a,b=side(i,j),side(j,i)
    design=np.column_stack((np.ones(len(i)),rings,a+b,np.abs(a-b),a[:,:5]*b[:,:5],
                            (a[:,:10]+b[:,:10])**2,((a[:,:5]-b[:,:5])**2)))
    return i,j,key,design
def fit_bonds():
    rows=[];keys=[];d=[]
    for e in records('R2','train'):
        x,adj=chemical(e)
        i,j,key,f=atom_descriptors(x,adj)
        rows.append(f);keys.append(key)
        d.append(np.linalg.norm(e['X'][i]-e['X'][j],axis=1))
    f=np.vstack(rows);code=np.concatenate(keys);values=np.concatenate(d)
    table={}
    for c in np.unique(code):
        mask=code==c
        v=values[mask].astype('d')
        center=float(np.median(v));beta=[]
        if len(v)>=40:
            X=f[mask];y=v-center
            scale=np.ones(len(y))
            for step in range(6):
                g=X.T*scale
                b=np.linalg.solve(g@X+2.7*np.eye(X.shape[1]),g@y)
                scale=.008/np.sqrt((y-X@b)**2+.008**2)
            beta=b.tolist()
        table[str(c)]=[center,beta]
    return table
def lengths(x,adj,table):
    i,j,key,X=atom_descriptors(x,adj)
    radii=np.array([.317,.765,.708,.655,.566])[x[:,:5].argmax(1)]
    d=radii[i]+radii[j]
    for t,c in enumerate(key):
        if str(c) in table:
            center,beta=table[str(c)]
            d[t]=center+np.clip(X[t]@beta,-.06,.06) if beta else center
    return edges(i,j,d)
def molecule(e,table):
    from scipy.sparse.csgraph import shortest_path
    x,adj=chemical(e)
    n=len(x);p=lengths(x,adj,table)
    metric=np.zeros((n,n),'f')
    metric[p.a,p.b]=metric[p.b,p.a]=p.d
    path=shortest_path(adj,directed=False,unweighted=True)
    total=shortest_path(metric,directed=False)
    if not np.isfinite(total).all():raise ValueError("Molecular connectivity")
    d=total*(.58+.42/np.maximum(1.,path))
    kind=x[:,:5].argmax(1)
    deg=adj.sum(1)
    for k in range(n):
        sites=np.flatnonzero(adj[k])
        a,b=np.triu_indices(len(sites),1)
        i,j=sites[a],sites[b]
        h=~adj[i,j].astype(bool)
        i,j=i[h],j[h]
        cos=-.5 if kind[k]==1 and deg[k]==3 else -.995 if kind[k]==1 and deg[k]==2 else -1/3
        u=metric[k,i];v=metric[k,j]
        d[i,j]=d[j,i]=np.sqrt(u*u+v*v-2*u*v*cos)
    i,j=np.nonzero(np.triu(path>1))
    q=edges(i,j,d[i,j],np.where(path[i,j]==2,.38,.012))
    info=vec(np.column_stack((x[:,:5],deg,x[:,10:15].sum(1),path.mean(1))))
    sig=hashlib.sha256(''.join(digest(e[k]) for k in ('feats','M','chords')).encode()).hexdigest()
    o=Observed('R2',sig,info,np.zeros(n,'i'),p,q,1.3,meta=dict(metric=vec(d),adj=adj))
    return o,Reference(vec(e['X']))
def molecule_seed(o):
    from scipy.spatial.distance import cdist
    d=o.meta['metric'].astype('d');n=len(o)
    x,negative=distance_embedding(d)
    x=x.astype('d')+.12*np.random.default_rng(815).normal(size=(n,3))
    p=join(o.local,o.far)
    w=np.zeros((n,n),'d')
    w[p.a,p.b]=w[p.b,p.a]=p.w
    inv=np.linalg.inv(np.diag(w.sum(1)+.035)-w)
    for t in range(26):
        r=np.maximum(cdist(x,x),.02)
        a=w*(d/r-1.)+.12*np.maximum(1.34/r-1.,0.)*(o.meta['adj']==0)
        np.fill_diagonal(a,0)
        x+=1.09*inv@(a.sum(1)[:,None]*x-a@x)
    return centre(relax(vec(x),o.local,21,.92,.001)),dict(negative_trace=negative)
def molecule_finish(o,x):
    return centre(relax(x,o.local,55,.93,.00015))

def partition(seq):
    n=len(seq)
    if n>300:raise ValueError("Continuity order")
    x=np.ascontiguousarray(seq,dtype='B')
    w=np.array([[0,0,0,1.65],[0,0,3.10,0],[0,3.10,0,.88],[1.65,0,.88,0]],'d')
    q=np.zeros((n,n),'f');mate=np.empty(n,'i');log=np.empty(2,'d')
    if library().partition(n,n,ptr(x),ptr(w),C.c_double(.055),C.c_double(2.8),ptr(q),ptr(mate),ptr(log)):
        raise ValueError("Partition")
    if np.max(q.sum(1))>1.0001:raise ArithmeticError("Marginal")
    return q,mate

def pair_design(seq):
    from scipy.sparse.csgraph import shortest_path
    p,mate=partition(seq)
    n=len(p);r=np.arange(n)
    occupancy=np.clip(p.sum(1),0,1)
    open_prob=1.-occupancy
    q=p.argmax(1)
    height=np.r_[0,np.cumsum(np.triu(p,1).sum(1)-np.triu(p,1).sum(0))][:-1]
    strength=np.maximum(p,p.T)
    graph=np.diag(np.ones(n-1),1)
    graph+=np.diag(np.ones(n-1),-1)
    link=(p>.22)&(abs(r[:,None]-r)>3)
    graph[link]=2.4+1.6*(1.-p[link])
    path=shortest_path(graph,method='FW')
    a,b=np.triu_indices(n,5)
    span=b-a;hop=path[a,b]
    one=np.eye(4,dtype='f')[seq]
    def support(i,j,dx,dy):
        return p[np.clip(i+dx,0,n-1),np.clip(j+dy,0,n-1)]
    def local(i,j):
        z=q[i]
        return np.column_stack([open_prob[i],occupancy[i]**2,p[i,z],height[i]/10.,height[i]<1.,
             (z>i)&(p[i,z]>.3),np.abs(z-j)/n*occupancy[i],np.tanh((z-j)*.15)*occupancy[i],
             np.exp(-.14*path[z,j])*occupancy[i],i/n,(n-1-i)/n,np.log1p(np.minimum(i,n-i-1))*.25])
    x=local(a,b);y=local(b,a)
    F=[np.ones((len(a),1)),np.column_stack([np.log1p(span),np.log1p(hop),span/n,hop/n,hop/span,
       np.minimum(hop,12)/12,np.minimum(span,24)/24,p[a,b],p[a,b]**.5,open_prob[a]*open_prob[b],
       x[:,3]*y[:,3],np.minimum(np.minimum(a,n-b-1),6)/6.,np.full(len(a),np.sqrt(n)*.1)]),
       x,y,np.abs(x-y)]
    pad=np.pad(one,((3,3),(0,0)))
    for k in (-2,-1,0,1,2):
        u=pad[a+3+k];v=pad[b+3-k]
        F.extend([(u[:,:,None]*v[:,None,:]).reshape(len(a),16),u,v])
    for k in (-4,-3,-2,-1,0,1,2,3,4):
        h=np.clip(a+k,0,n-1);t=np.clip(b-k,0,n-1)
        F.append(np.column_stack([open_prob[h],open_prob[t],open_prob[h]*open_prob[t],
               support(a,b,k,0),support(a,b,0,k),support(a,b,k,-k)]))
    for k in (3,6,9,12,16,24,36,48):
        F.append(np.column_stack([np.exp(-.5*((hop-k)/3.)**2),np.exp(-.5*((span-k)/4.)**2)]))
    return ids(a),ids(b),vec(np.column_stack(F)),p,mate,path,occupancy
def backbone_frame(x):
    # The tangent, principal normal and binormal use covalent neighbours only.
    a=x.astype('d')
    u=a[1:-1]-a[:-2];v=a[2:]-a[1:-1]
    def normalize(z):return z/np.maximum(np.linalg.norm(z,axis=1,keepdims=True),1.e-7)
    t=normalize(u+v);b=normalize(np.cross(u,v))
    frame=np.stack([t,np.cross(b,t),b],axis=1)
    return np.concatenate([frame[:1],frame,frame[-1:]])
def transport(x,a,b):
    f=backbone_frame(x)
    r=x[b].astype('d')-x[a]
    r/=np.maximum(np.linalg.norm(r,axis=1)[:,None],1.e-6)
    return np.column_stack((np.einsum('ijk,ik->ij',f[a],r),np.einsum('ijk,ik->ij',f[b],-r)))
def train_chain():
    from scipy.optimize import minimize
    from scipy.special import expit
    from collections import defaultdict
    groups=defaultdict(list)
    for e in records('R1','train'):groups[digest(e['feats'][:,:4])].append(e)
    allx=[];labels=[];mass=[];lengths=[];scale=[];orientation=[]
    rng=np.random.default_rng(591)
    for g in groups.values():
        seq=g[0]['feats'][:,:4].argmax(1)
        i,j,F,*_=pair_design(seq)
        d=np.array([np.linalg.norm(e['X'][i]-e['X'][j],axis=1) for e in g])
        hit=(d<8.).mean(0)
        valid=j-i>=12
        select=(rng.random(len(i))<.32)|(hit>0)
        allx.append(F[select])
        orientation.append(np.mean([transport(e["X"],i[select],j[select]) for e in g],axis=0))
        labels.append(hit[select]);mass.append((valid*np.where(hit>0,1.,1./.32))[select])
        lengths.append(d.mean(0)[select]);scale.append(np.where(hit[select]>0,1.,1./.32))
    X=np.vstack(allx).astype('d')
    h=np.concatenate(labels);weight=np.concatenate(mass)
    y=np.concatenate(lengths);m=np.concatenate(scale)
    v=X.T*m
    distance=np.linalg.solve(v@X+520.*np.eye(X.shape[1]),v@y)
    directions=np.linalg.solve(v@X+890.*np.eye(X.shape[1]),v@np.vstack(orientation))
    def f(t):
        z=X@t
        loss=weight@(np.logaddexp(0.,z)-h*z)
        grad=X.T@(weight*(expit(z)-h))
        return loss+8.*(t[1:]@t[1:]),grad+16.*np.r_[0.,t[1:]]
    trial=np.zeros(X.shape[1]);trial[0]=-5.
    ans=minimize(f,trial,jac=True,method='L-BFGS-B',options=dict(maxiter=260,ftol=1.e-10))
    return dict(author=CREDIT,groups=len(groups),contour=calibrate(list(groups.values())),distance=distance.tolist(),axes=directions.tolist(),close=ans.x.tolist(),objective=float(ans.fun))
def ribbon(e,field):
    # Only the four observed symbols enter the metric construction.
    raw=vec(e['feats'][:,:4]);n=len(raw)
    seq=raw.argmax(1);ii=np.arange(n)
    a,b,F,P,mate,path,occ=pair_design(seq)
    metric=np.zeros((n,n),'f')
    axes=np.zeros((n,n,3),'f')
    projected=F@np.asarray(field['axes'])
    axes[a,b]=projected[:,:3];axes[b,a]=projected[:,3:]
    predicted=np.clip(F@np.asarray(field['distance']),10.,42.)
    default=np.clip(5.8*path[a,b]**.61,11.,38.)
    metric[a,b]=metric[b,a]=(.62*predicted+.38*default)*np.clip((n/90.)**.15,.88,1.23)
    w=np.full_like(metric,.005)
    for k,d in enumerate((0.,6.12,11.60,16.20,19.78,22.35,24.,25.1,26.2)):
        if k==0:continue
        i,j=ii[:-k],ii[k:]
        t=(occ[i]+occ[j])*.5
        length=d*(1.+(t-.55)*np.array([0.,.01,.045,.075,.09,.08,.063,.04,.02])[k])
        metric[i,j]=metric[j,i]=length
        w[i,j]=w[j,i]=[0.,4.3,1.75,1.1,.71,.39,.19,.075,.045][k]
    # The antiparallel cross profile is a distance template. A signed
    # cross vote below requires two simultaneous posterior thresholds.
    numerator=np.zeros_like(metric);total=np.zeros_like(metric)
    left,right=np.nonzero(np.triu(P>.22,4))
    for step,d in enumerate((18.8,19.8,19.3,17.5,15.05,12.59,11.55,13.07,16.75)):
        for i,j in [(left,right),(right,left)]:
            k=j+step-4
            ok=(k>=0)&(k<n)&(abs(i-k)>4)
            l=i[ok];r=k[ok]
            mass=P[l,j[ok]]**2*(1.9 if step==4 else .48)
            np.add.at(numerator,(l,r),d*mass)
            np.add.at(total,(l,r),mass)
    total=(total+total.T)*.5
    numerator=(numerator+numerator.T)*.5
    metric=(w*metric+numerator)/(w+total)
    w+=total
    score=F@np.asarray(field['close'])
    eligible=(b-a>=12)&(total[a,b]<.03)
    rank=np.flatnonzero(eligible)
    rank=rank[np.argsort(-score[rank],kind='stable')]
    taken=np.zeros(n,'i');chosen=[]
    for t in rank:
        i=a[t];j=b[t]
        if taken[i]>=2 or taken[j]>=2:continue
        if any(abs(i-a[k])+abs(j-b[k])<=1 for k in chosen):continue
        chosen.append(t)
        taken[i]+=1;taken[j]+=1
        if len(chosen)>=min(16,max(6,n//7)):break
    g=ids(chosen);u,v=a[g],b[g]
    z=(score[g]-np.median(score[rank]))/max(.2,np.std(score[rank])) if len(g) else np.empty(0)
    contact=edges(u,v,6.65,np.clip(.21+.125*z,.22,.85))
    chain=edges(ii[:-1],ii[1:],np.diag(metric,1),3.2)
    i,j=np.triu_indices(n,2)
    extra=edges(i,j,metric[i,j],w[i,j])
    quad=ids(ii[:-3,None]+np.arange(4))
    confidence=vec(.15+.85*occ[quad].mean(1)**2)
    a,b=np.nonzero(np.triu(P>.85,5))
    valid=P[a+1,b-1]>.85
    a,b=a[valid],b[valid]
    cross=ids(np.column_stack((a,a+1,b,b-1)))
    post=vec(np.minimum(P[a,b],P[a+1,b-1]))
    info=vec(np.column_stack([raw,occ,P.max(1),ii/(n-1),path.mean(1)]))
    obs=Observed('R1',digest(raw),info,np.zeros(n,'i'),chain,join(contact,extra),6.08,
        meta=dict(metric=metric,mass=w,contour=contour_prior(n,field["contour"]),axes=axes,quad=quad,confidence=confidence,cross=cross,posterior=post,contact=contact))
    return obs,Reference(vec(e['X']))
