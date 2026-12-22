# (c) 2026 Vlad-Andrei Pomirleanu
"""Vectorized learned operators. The last contraction is the reported prediction."""
from functools import lru_cache
import math
import numpy as np
import mlx.core as mx
from . import coupling
from .factor import MODES,slots
from .observations import pair_task,outputs
from .runtime import fp,ix
from seal import ensure

DENSE='Dense-TriMul'
MIX='Pairmixer'
FNO='Point-FNO-3D'
VECTOR='PaiNN'
ATTN='GeoLinAttn'
S16='SchurOp-16'
S32='SchurOp-32'
STANDARD='Standard-16'
FAST='Fast-16'
LOW='BF16-16'
BASE=(DENSE,MIX,FNO,VECTOR,ATTN)
PRIMARY=(*BASE,S16,S32,STANDARD,'Global-16','Random-16',FAST,LOW)
STUDENTS=(MIX,ATTN,'SchurOp-8','Random-8',S16,'Random-16',S32,'Random-32',STANDARD,'Global-16',FAST,LOW)
PRECISION={'fp32':mx.float32,'bf16':mx.bfloat16,'fp16':mx.float16}
C=32
M=8
D=112
A=128
LAYERS=4
SPECTRAL=3
GROUPS=4
RANK=8
def native(name):return name in MODES and name not in (STANDARD,LOW)
def precision_for(name):return 'bf16' if name==LOW else 'fp32'
def families(task):return STUDENTS if task=='N3b' else PRIMARY

def total(task):
    return 4096*coupling.blocks(task)+(113*outputs(task) if pair_task(task) else 1024+65*int(task=='N2'))
def metadata(name,task):
    """Use every remaining coefficient in residual site transitions and affine terms."""
    shapes={}
    def add(key,*dims,gain=.90):
        shapes[key]=(dims,gain)
    if pair_task(task):
        add('read',112,outputs(task),gain=.54);add('bias',outputs(task),gain=0.)
    else:
        if task=='N2':
            add('scalar',64,1,gain=.18);add('offset',1,gain=0.)
        if name==VECTOR:add('vector',64,1,gain=.11)
        else:add('vector',64,16,gain=.028)
    if name in MODES:
        add('weights',coupling.blocks(task),64,64)
    elif name in (DENSE,MIX):
        add('single',64,64);add('outer',64,2*C);add('pair',16,C)
        for l in range(2):
            s=str(l)
            if name==DENSE:
                add(s+'sides',C,8*M)
                add(s+'contraction',2*M,C,gain=.5)
            else:
                add(s+'directions',C,2*C)
                add(s+'transpose',C,C,gain=.52)
            add(s+'gate',C,C)
            add(s+'swiglu',C,2*C)
            add(s+'transition',C,C,gain=.62)
        add('attention',C,4);add('query',64,128);add('value',64,64)
        add('back',64,64);add('summary',C,64)
    elif name==FNO:
        add('single',64,64)
        for l in range(SPECTRAL):
            s=str(l)
            add(s+'embed',64,M);add(s+'spectral',2,1728,M,M,gain=.62)
            add(s+'lift',M,64);add(s+'local',64,64);add(s+'mix',64,64)
    elif name==ATTN:
        add('single',64,A);add('return',A,64)
        for l in range(LAYERS):
            s=str(l);add(s+'qkv',A,3*A);add(s+'fusion',2*A,A,gain=.7)
            add(s+'up',A,384);add(s+'down',192,A,gain=.68)
    elif name==VECTOR:
        add('single',64,D);add('return',D,64);add('vreturn',D,64)
        for l in range(LAYERS):
            s=str(l)
            add(s+'first',D,D);add(s+'second',D,3*D)
            add(s+'filter',16,3*D,gain=.72)
            add(s+'uv',D,2*D,gain=.65)
            add(s+'combine',2*D,D);add(s+'split',D,3*D,gain=.61)
    else:raise ValueError('Unknown model')
    left=total(task)-sum(math.prod(a) for a,g in shapes.values())
    ensure(left>=0,'Parameter budget')
    if left:
        width,remain=divmod(left,128)
        depth=3 if width>2304 else 2 if width>512 else 1
        for i in range(depth):
            k=width//depth+int(i<width%depth)
            if k:
                prefix='early_' if i==0 and name in (DENSE,MIX) else ''
                suffix='' if prefix else str(i)
                add(prefix+'up'+suffix,64,k);add(prefix+'down'+suffix,k,64,gain=.65)
        if remain:add('affine',remain,gain=0.)
    ensure(sum(math.prod(a) for a,g in shapes.values())==total(task),'Exact count')
    return shapes

def start(name,task,seed):
    rng=np.random.default_rng(seed)
    ans={}
    for key,(shape,gain) in metadata(name,task).items():
        if key=='weights':ans[key]=coupling.initial(task,seed);continue
        sigma=gain/math.sqrt(shape[-2]) if len(shape)>1 else gain
        ans[key]=fp(rng.normal(0,sigma,size=shape)) if sigma else np.zeros(shape,'f')
    return ans
def variables(state):
    result={k:mx.array(v) for k,v in state.items()}
    mx.eval(result)
    return result
def norm(x):return mx.fast.rms_norm(x,None,1.e-5)
def gate(x):
    a,b=mx.split(x,2,axis=-1)
    return a*mx.sigmoid(a)*b
def finish(w,h):
    for i in range(3):
        if 'up'+str(i) in w:
            x=norm(h)@w['up'+str(i)]
            h=h+(x*mx.sigmoid(x))@w['down'+str(i)]
    if 'affine' in w:
        u=w['affine']
        r=mx.pad(u,(0,128-u.size)).reshape(2,64)
        h=h*(1.+r[0])+r[1]
    return mx.tanh(h)

def fourier_positions(o):
    x=o.x
    return fp((x-x.min(0))*(2*np.pi)/np.maximum(np.ptp(x,axis=0),2.))
def frequencies():
    return fp(np.stack(np.meshgrid(np.arange(1,13),np.arange(-6,6),np.arange(-6,6),indexing='ij'),axis=0).reshape(3,-1))
def spectral_coeff(w,s,u,v):
    a,b=w[s+'spectral'][0],w[s+'spectral'][1]
    m=lambda x,y:mx.sum(x[:,:,None]*y,axis=1)
    return m(u,a)-m(v,b),m(u,b)+m(v,a)
def lift_layer(w,s,h,near,r,cos,sin,u,v,count):
    field=(cos@u-sin@v)*(1./math.sqrt(1728*count))
    pool=mx.sum(mx.softmax(-r*.36,axis=-1)[:,:,None]*h[near],axis=1)
    return h+.57*mx.tanh(field@w[s+'lift']+pool@w[s+'local']+h@w[s+'mix'])
def fourier(w,f,near,r,x,freq):
    phase=x@freq
    cos=mx.cos(phase).astype(f.dtype);sin=mx.sin(phase).astype(f.dtype)
    h=mx.tanh(f@w['single'])
    for l in range(SPECTRAL):
        s=str(l);emb=h@w[s+'embed']
        u,v=spectral_coeff(w,s,cos.T@emb,-sin.T@emb)
        h=lift_layer(w,s,h,near,r,cos,sin,u,v,len(f))
    return finish(w,h)

def features(q):return 1.+mx.where(q>=0,q,mx.expm1(q))
def qkv(w,s,h):
    x=(norm(h)@w[s+'qkv']).reshape(len(h),3,GROUPS,A//GROUPS)
    return x[:,0],x[:,1],x[:,2]
def statistics(k,v):
    x=features(k).transpose(1,2,0);y=v.swapaxes(0,1)
    return x@y,mx.sum(x,axis=2)
def linear_layer(w,s,h,q,local_k,local_v,r,m,z):
    t=features(q).swapaxes(0,1)
    numerator=(t@m).swapaxes(0,1)
    den=mx.sum(t*z[:,None,:],axis=-1).T
    global_out=numerator/(den[:,:,None]+.0001)
    logits=mx.sum(q[:,None]*local_k,axis=-1)/math.sqrt(A//GROUPS)-.22*r[:,:,None]
    local_out=mx.sum(mx.softmax(logits,axis=1)[:,:,:,None]*local_v,axis=1)
    mix=mx.concatenate((global_out,local_out),axis=2).reshape(len(h),2*A)
    y=h+mix@w[s+'fusion']
    return y+gate(norm(y)@w[s+'up'])@w[s+'down']
def linear(w,f,near,r):
    h=f@w['single']
    for l in range(LAYERS):
        s=str(l);q,k,v=qkv(w,s,h)
        h=linear_layer(w,s,h,q,k[near],v[near],r,*statistics(k,v))
    return finish(w,h@w['return'])

def radial(r):
    d=mx.minimum(r/18.,1.)
    angle=math.pi*d
    basis=mx.sin(angle[:,:,None]*mx.arange(1,17,dtype=mx.float32))
    return (basis*((1.+mx.cos(angle))*.5/mx.maximum(r,.06))[:,:,None]).astype(r.dtype)
def message(w,s,h):
    t=norm(h)@w[s+'first']
    return (t*mx.sigmoid(t))@w[s+'second']
def vector_layer(w,s,h,v,msg,other,rbf,unit):
    gates=(rbf@w[s+'filter'])*msg
    a,b,c=mx.split(gates,3,axis=-1)
    h=h+.25*mx.sum(a,axis=1)
    dv=c[:,:,None,:]*other+unit[:,:,:,None]*b[:,:,None,:]
    v=v+.25*mx.sum(dv,axis=1)
    u,t=mx.split(v@w[s+'uv'],2,axis=-1)
    magnitude=mx.sqrt(mx.sum(t*t,axis=1)+.0001)
    joint=mx.concatenate((norm(h),magnitude),axis=1)@w[s+'combine']
    l,m,r=mx.split((joint*mx.sigmoid(joint))@w[s+'split'],3,axis=-1)
    return h+l+m*mx.sum(u*t,axis=1),v+u*r[:,None,:]
def vector_network(w,f,near,r,unit):
    h=f@w['single'];v=mx.zeros((len(f),3,D),dtype=f.dtype)
    b=radial(r)
    for l in range(LAYERS):
        s=str(l)
        h,v=vector_layer(w,s,h,v,message(w,s,h)[near],v[near],b,unit)
    h=finish(w,h@w['return'])
    return h,(v@w['vreturn'])*(1.+h[:,None,:])

def initial_pair(w,h,e):
    a,b=mx.split(h@w['outer'],2,axis=-1)
    return mx.tanh(a[:,None,:]+b[None,:,:]+e@w['pair'])
def sides(w,s,z):
    x=norm(z)@w[s+'sides']
    r,g=mx.split(x,2,axis=-1)
    return mx.split(mx.tanh(r)*mx.sigmoid(g),4,axis=-1)
def triangle(left,right,incoming=False):
    a=(1,0) if incoming else (0,1)
    l=left.transpose(2,*a);r=right.transpose(2,*a)
    return (l@r.swapaxes(1,2)).transpose(1,2,0)*(1./math.sqrt(len(left)))
def pair_block(name,s,w,z):
    v=norm(z)
    if name==DENSE:
        l,r,a,b=sides(w,s,z)
        out=triangle(l,r)
        inc=triangle(a,b,True)
        y=mx.concatenate((out,inc),axis=2)@w[s+'contraction']
    else:
        left=mx.mean(v,axis=1)@w[s+'directions'][:,:C]
        right=mx.mean(v,axis=0)@w[s+'directions'][:,C:]
        y=left[:,None,:]+right[None,:,:]+v.swapaxes(0,1)@w[s+'transpose']
    u=z+mx.sigmoid(v@w[s+'gate'])*y
    return u+gate(norm(u)@w[s+'swiglu'])@w[s+'transition']
def single(w,h,z):
    n=len(h);x=(h@w['query']).reshape(n,2,4,16)
    q=x[:,0].swapaxes(0,1);k=x[:,1].transpose(1,2,0)
    bias=(z@w['attention']).transpose(2,0,1)
    attn=mx.softmax(q@k*.25+bias,axis=-1)
    values=(h@w['value']).reshape(n,4,16).swapaxes(0,1)
    attention=(attn@values).swapaxes(0,1).reshape(n,64)
    return h+attention@w['back']+mx.mean(z,axis=1)@w['summary']
def dense(w,f,e,name):
    h=mx.tanh(f@w['single'])
    h=transition_start(w,h)
    z=initial_pair(w,h,e)
    for l in range(2):z=pair_block(name,str(l),w,z)
    return finish(w,single(w,h,z)),z
def transition_start(w,h):
    if 'early_up' not in w:return h
    t=norm(h)@w['early_up']
    return h+(t*mx.sigmoid(t))@w['early_down']

def pair_readout(w,h,j,u,v,feat):
    left,right=h[u],h[v]
    # The two endpoints have a shared symmetric product and sum.
    shared=.5*(left+right)+.35*left*right
    basis=mx.concatenate((shared,j,feat),axis=1)
    return basis@w['read']+w['bias']
def pair_basis(name,h,aux,u,v,raw_signal):
    if name in (DENSE,MIX):return .5*(aux[u,v]+aux[v,u])
    if name==VECTOR:return mx.sum(aux[u,:,:32]*aux[v,:,:32],axis=1)
    difference=h[u,:32]-h[v,:32]
    delta=difference*difference
    if name in MODES:return delta*(.5+raw_signal[:,None])
    return delta

def point_readout(w,h,direction,name,task):
    if name==VECTOR:
        v=(direction@w['vector'])[:,:,0]
    else:
        # Linear projection on the vector feature basis h_ic * e_ikd.
        v=mx.sum((h@w['vector'])[:,:,None]*direction,axis=1)
    if task=='N2':return mx.concatenate((h@w['scalar']+w['offset'],v),axis=1)
    return v

def loss(task,p,gold):
    p=p.astype(mx.float32)
    if task=='N1':
        log_d=p[:,:64];contact=p[:,64]
        target=gold[:,0].astype(mx.int32)
        dist=mx.logsumexp(log_d,axis=1)-mx.take_along_axis(log_d,target[:,None],axis=1)[:,0]
        binary=mx.logaddexp(contact,0.)-gold[:,1]*contact
        valid=gold[:,2]
        return mx.mean(dist)+.7*mx.sum(valid*binary*(1.+9.*gold[:,1]))/mx.maximum(1.,valid.sum())
    diff=p-gold
    if task=='N2':return mx.mean(diff[:,0]**2)+12.*mx.mean(diff[:,1:]**2)
    if task=='N3a':return mx.mean(diff**2)/(.35**2)
    return mx.mean(diff**2)
def project(name,task,w,h,aux,direction,questions):
    if pair_task(task):
        u,v,feat,signal=questions
        j=pair_basis(name,h,aux,u,v,signal)
        return pair_readout(w,h,j,u,v,feat)
    return point_readout(w,h,aux if name==VECTOR else direction,name,task)

def encode(name,w,fields):
    f,near,r,unit,one,two=fields
    if name in (DENSE,MIX):return dense(w,f,one,name)
    if name==VECTOR:return vector_network(w,f,near,r,unit)
    if name==FNO:return fourier(w,f,near,r,one,two),None
    if name==ATTN:return linear(w,f,near,r),None
    if name in MODES:return coupling.floating(f,one,two,w['weights'],mx),None
    raise ValueError('Unknown model')
