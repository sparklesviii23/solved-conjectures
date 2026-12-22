# (c) 2026 Vlad-Andrei Pomirleanu
"""Independent CPU equations. No Metal operations in the reference calculation."""
import torch as t
import numpy as np
from seal import ensure
from v3.geometry import DET
from functools import partial

def arr(a):
    return t.from_numpy(np.array(a,copy=True))

def overlap(x,a,op="multiply",v=None):
    """Row-blocked compact integral. No square matrix of site pairs."""
    n=len(x)
    out=t.empty_like(x if op=='gradient' else a)
    R=x.new_tensor([1.,1.75,3.,5.,8.5,14.,24.,40.])
    for i in range(0,n,min(48,n-1)):
        z=slice(i,min(i+min(48,n-1),n))
        d=x[z,None,:]-x[None,:,:]
        r=t.linalg.vector_norm(d,dim=2,keepdim=True)
        s=r/R
        cut=t.clamp_min(1.-s,0.)
        poly=1.+s*(4.+s*(3.+.75*s))
        if op=='multiply':
            area=cut.square().square()*poly
            area[t.arange(len(d)),t.arange(i,z.stop)]=0.
            out[z]=(area*a[None]).sum(1)
        else:
            prime=4.+s*(6.+2.25*s)
            f=(cut*prime-4.*poly)*cut.pow(3)/(r*R).clamp_min(1.e-25)
            if op=='gradient':
                g=(f*(v[z,None]*a[None]+a[z,None]*v[None])).sum(2)
                out[z]=(d*g[...,None]).sum(1)
            else:
                g=(d*(v[z,None]-v[None])).sum(2)
                out[z]=(f*g[...,None]*a[None]).sum(1)
    return out

class Slope(t.autograd.Function):
    """The mixed weight derivative needs both charge adjoints."""
    @staticmethod
    def forward(ctx,x,a,v):
        ctx.save_for_backward(x,a,v)
        return overlap(x,a,'gradient',v)
    @staticmethod
    def backward(ctx,d):
        x,a,v=ctx.saved_tensors
        return None,overlap(x,v,'direction',d),overlap(x,a,'direction',d)

class Integral(t.autograd.Function):
    @staticmethod
    def forward(ctx,x,a):
        ctx.save_for_backward(x,a)
        return overlap(x,a)
    @staticmethod
    def backward(ctx,d):
        x,a=ctx.saved_tensors
        return Slope.apply(x,a,d),Integral.apply(x,d)

def phi(y,j):
    diff=y[j]-y[:,None]
    d=diff[:,:,:3]
    rr=(d*d).sum(-1)
    k=(y[j,3]+y[:,3:4])*.5
    r=(rr+1.e-12).sqrt()
    if len(y)==16:
        cut=t.ones_like(r);cut[:,15]=0.
    else:
        z=r/r[:,-1:]
        cut=t.cos(t.pi*.5*((z-.7)/.3).clamp(0,1)).square()
        cut=t.where(z>=1,0.,cut)
    width=y.new_tensor([.25,.4,.8,1.6])
    dr=(rr[:,:,None]+width.square()).sqrt()
    rates=t.stack([k*0.,k*0.+.05,k*0.+.10,k*0.+.25,k],dim=2)
    soft=t.exp(-dr[...,None]*rates[:,:,None,:])/dr[...,None]
    g=t.exp(-rr[:,:,None]/y.new_tensor([1.,4.,16.,64.]))
    basis=t.cat((soft.flatten(2),g),dim=2)*cut[:,:,None]
    return cut,basis,basis.mean(1),(d.transpose(1,2)@basis[:,:,4:20:5])/16.

def local_gradient(y,j):
    d=y[j]-y[:,None]
    a=d[:,:,:3]
    w=1./(.25+a.square().sum(-1))
    if len(y)==16:w[:,15]=0.
    h=a.transpose(1,2)*w[:,None]
    return t.linalg.solve(h@a+.0001*t.eye(3,dtype=y.dtype),h@d[:,:,3:])[:,:,0]

def sym(b,j,a):
    dst=t.zeros((len(a),b.size(-1)),dtype=a.dtype)
    dst=dst.index_add(0,j.flatten(),(a[:,None]*b).flatten(0,1))
    return .5*(dst+(a[j]*b).sum(1))

def factors(x,z,j,cut,tier):
    n=len(x)
    groups=(np.arange(n)+tier.shift)//tier.block
    counts=np.bincount(groups)
    idb=arr(groups)
    mask=t.arange(int(counts.max()))[None,:]<arr(counts)[:,None]
    rows=t.zeros_like(mask,dtype=t.long)
    rows[mask]=t.arange(n)
    a,p,_,_=tier.take(0,len(counts))
    a=arr(a).long();p=arr(p).long()
    def K(i,k):
        d=x[i][:,:,None]-x[k][:,None,:]
        r=(d.square().sum(-1)+.16).sqrt()-.4
        element=(z[i][:,:,None]==z[k][:,None,:]).to(x.dtype)*.04+.96
        diag=(i[:,:,None]==k[:,None,:]).to(x.dtype)*.01
        valid=(i[:,:,None]>=0)&(k[:,None,:]>=0)
        return valid[:,None]*(element[:,None]*t.exp(-r[:,None]/x.new_tensor([2.,5.,12.5,25.,50.])[None,:,None,None])+diag[:,None])
    def reg(i):return t.diag_embed((i<0).to(x.dtype))[:,None]
    kp=K(p,p)
    raw=K(rows,p)*mask[:,None,:,None]
    u=raw
    if a.size(1):
        ap=K(a,p)
        bridge=t.linalg.solve(K(a,a)+reg(a),ap)
        kp=kp-ap.transpose(-1,-2)@bridge
        u=u-(K(rows,a)*mask[:,None,:,None])@bridge
    # The independent reference uses direct solves and has no stored inverse input.
    dual=t.linalg.inv(kp+reg(p))
    v=u@dual
    def unpack(d):return d.permute(0,2,1,3)[mask]
    y=x/32.
    obs=t.cat([t.ones_like(y[:,:1]),y,y.square().sum(1,keepdim=True)],dim=1)
    up=u.transpose(2,3)@obs[rows][:,None]
    moments=unpack(v@(up/(1.+raw.sum(2))[...,None]))
    s=moments[:,:,0]
    m=moments[:,:,1:4].transpose(1,2)
    h=y.square().sum(1,keepdim=True)*s-2.*(y[:,:,None]*m).sum(1)+moments[:,:,4]
    vec=y[:,:,None]*s[:,None,:]-m
    uu=unpack(u);vv=unpack(v)
    diag=(uu*vv).sum(-1)
    adj=(uu[j]*vv[:,None]).sum(-1)*((idb[j]==idb[:,None])*cut)[:,:,None]
    def apply(a):
        l=a[rows].permute(0,2,1)[:,:,:,None]
        tot=unpack(v@(u.transpose(2,3)@l))[:,:,0]
        return tot-diag*a-sym(adj,j,a)
    b=None
    if tier.label=='global':
        d=(u[0,-1]@dual[0,-1]).sum(1,keepdim=True)
        b=d/(0.0009+d.square()).sqrt()
    return t.cat([s,h],dim=1),vec,apply,b

def amplitudes(w,s,v):
    h=s@w["input"]
    r=None
    for i in range(4):
        key=str(i)+'_'
        def get(c):return w[key+c]
        z=v if r is None else t.cat((v,r),dim=2)
        a,b,d=(z@get("mix")).chunk(3,dim=2)
        a1=t.sqrt(1.e-6+a.square().sum(1))
        m=t.cat([h,a1,(a*b).sum(1)],dim=1)
        m=m*t.rsqrt(m.square().mean(1,keepdim=True)+1.e-5)
        m=m*get("gain")+get("bias")
        n=t.nn.functional.silu(m@get("expand"))@get("reduce")
        h=h+.25*n[:,:64]
        dr=d*t.sigmoid(n[:,None,64:])
        r=dr if r is None else r+dr
    h=t.cat([h[:,:56],h[:,56:]+t.sqrt(1.e-6+r.square().sum(1))],dim=1)
    h=h/t.sqrt(1.+h.square().mean(1,keepdim=True))
    u=h@w['read']
    a=u/8.+w['amplitude']
    a=t.cat([a[:,:21],a[:,21:]+.1*h[:,:26]*w['polar']],dim=1)
    b=a[:,:8]-2.*a[:,:8].mean(1,keepdim=True)
    radii=h.new_tensor([1.,1.75,3.,5.,8.5,14.,24.,40.])
    c=t.tanh(b)*2.5/t.sqrt(1.5+radii.square())
    g=t.tanh(a[:,8:23])*h.new_tensor([.008,.003,.001,.0005,.00025]*3)/8.
    return t.cat([c,g,.012*t.tanh(a[:,23:])],dim=1)

def run(l,weights,target,wide=True):
    ensure(l.name==DET and 16<=l.n<=4160,'Independent reference size')
    t.set_num_threads(4)
    d=t.float64 if wide else t.float32
    w={k:arr(a).to(d).requires_grad_() for k,a in weights.items()}
    y=arr(np.c_[l.xyz,l.k]).to(d).requires_grad_()
    j=arr(l.near).long()
    q=arr(l.q).to(d)[:,None]
    x=y[:,:3]
    z=arr(l.z)
    cut,basis,scalar,vector=phi(y,j)
    tiers=[factors(x,z,j,cut,m) for m in l.levels]
    def average(k):
        a,b,c,f=[u[k] for u in tiers]
        return .1*(a+.5*(b+c)+f)
    k=y[:,3:4]
    stationary=t.cat([t.ones_like(k),20.*(k-.08),z[:,None].to(d)/16.],dim=1)
    a=amplitudes(w,t.cat([stationary,scalar,average(0)],1),t.cat([vector,average(1)],2))
    F,G,H,J=[v[2] for v in tiers]
    D=tiers[0][3]*t.exp(-((k-.08)/6.)*x.new_tensor([1.,1.75,3.,5.,8.5,14.,24.,40.]))
    def action(source):
        b,g,m,f,r=source.split((8,5,5,5,24),dim=1)
        return t.cat([D*Integral.apply(x,D*b),F(g),.5*(G(m)+H(m)),J(f),sym(basis,j,r)],dim=1)
    u=.5*(a*action(q.expand(-1,47))+action(a*q)).sum(1)
    g=t.autograd.grad(.5*(q[:,0]*u).sum(),y,create_graph=True)[0]
    force=-g[:,:3]-g[:,3:]*local_gradient(y.detach(),j)
    goal=arr(target).to(d)
    value=(u-goal[:,0]).square().mean()+12.*(force-goal[:,1:]).square().mean()
    grad=t.autograd.grad(value,tuple(w.values()))
    out=t.cat([u[:,None],force],dim=1).detach().numpy()
    return out,float(value.detach()),{k:a.detach().numpy() for k,a in zip(w,grad)}
