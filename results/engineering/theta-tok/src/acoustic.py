# (c) 2026 Vlad-Andrei Pomirleanu
"""Rate-matched block coders on 16 kHz signed waveform ordinates."""
import ctypes as C
import math
import time
import numpy as np
from common import ptr
from codec import lib, P, I

RATE=16000
SIZE=16
STEP=320
N=640
CODES=256
WINDOW=np.hanning(N).astype("f")
LSD=np.hanning(512).astype("f")
COS=np.cos(np.pi*(np.arange(16)[:,None]+.5)*np.arange(16)/16).astype("f")/np.sqrt(np.float32(8.))
COS[:,0]/=np.sqrt(2.)

def lift(x,inv=False):
    a=np.ascontiguousarray(x,"i4")
    if a.ndim!=2 or a.shape[1]!=16:
        raise ValueError("Wave dimension")
    f=lib().tk_wave
    f.argtypes,f.restype=[P,P,I,I],I
    out=np.empty_like(a)
    if f(ptr(a),ptr(out),len(a),int(inv)):
        raise ValueError("Wave range")
    return out

def nearest(x,c):
    out=np.empty(len(x),"u1")
    h=(c*c).sum(1)
    for i in range(0,len(x),1024):
        z=x[i:i+1024]
        d=z@c.T
        d*=-2
        d+=h
        out[i:i+len(z)]=np.argmin(d,axis=1)
    return out

def descriptor(raw):
    a=raw.astype("f")/32768
    q=lift(raw).astype("f")/32768
    # Combine the physical metric with one quarter of the lifting norm.
    return np.concatenate([a,q*.5],axis=1)

def theta_train(x,v,rng,iterations=20):
    data=descriptor(x)
    val=descriptor(v)
    # Start with a spread of block energies, including low-amplitude excursions.
    order=np.argsort(np.linalg.norm(data,axis=1))
    use=order[rng.integers(len(x)//256,size=256)+np.arange(256)*(len(x)//256)]
    c=data[use].copy()
    best,chosen,trace=math.inf,None,[]
    for _ in range(iterations):
        i=nearest(data,c)
        count=np.bincount(i,minlength=256)
        sums=np.stack([np.bincount(i,weights=a,minlength=256) for a in x.T],axis=1)
        means=sums/np.maximum(count[:,None],1)
        if not count.all():
            bad=np.flatnonzero(count==0)
            error=((data-c[i])**2).sum(1)
            means[bad]=x[np.argsort(error)[-len(bad):]]
        frames=np.rint(means).astype("i4")
        c=descriptor(frames)
        q=nearest(val,c)
        loss=float(np.mean((v.astype("f")-frames[q])**2))
        trace.append(loss)
        if loss<best:
            chosen=lift(frames)
            best=loss
    return chosen,trace

def theta_encode(x,book):
    return nearest(descriptor(x),descriptor(lift(book,True)))

def theta_decode(i,book):
    return lift(book[i],True).astype("i2")

def scalar_train(x):
    proj=x.astype("f")@COS[:,:3]
    levels=[]
    for k,m in enumerate((16,4,4)):
        z=proj[:,k]
        c=np.quantile(z,(np.arange(m)+.5)/m)
        for _ in range(20):
            ix=np.searchsorted((c[1:]+c[:-1])*.5,z)
            totals=np.bincount(ix,minlength=m)
            c=np.where(totals,np.bincount(ix,z,minlength=m)/np.maximum(1,totals),c)
        levels.append(c.astype("f"))
    return levels

def scalar_encode(x,levels):
    coeff=x.astype("f")@COS[:,:3]
    ix=[np.searchsorted((c[1:]+c[:-1])*.5,coeff[:,k]).astype("u1") for k,c in enumerate(levels)]
    return ix[0]+16*ix[1]+64*ix[2]

def scalar_decode(idx,levels):
    a,b,c=levels
    z=np.stack([a[idx%16],b[(idx//16)%4],c[idx//64]],axis=1)
    return np.clip(np.rint(z@COS[:,:3].T),-32768,32767).astype("i2")

def vae_encode(x,state):
    a,b,c,d,_,_,_,_,code,scale=state
    hidden=np.tanh((x.astype("f")/scale)@a+b)
    return nearest(hidden@c+d,code)

def vae_decode(idx,state):
    _,_,_,_,e,f,g,h,code,scale=state
    hidden=np.tanh(code[idx]@e+f)
    return np.clip(np.rint((hidden@g+h)*scale),-32768,32767).astype("i2")

def vae_train(x,v,rng,steps=1600):
    """Two nonlinear maps, nearest-vector bottleneck, commitment and EMA centroids."""
    scale=np.array(max(64.,float(np.sqrt(np.mean(x.astype("f")**2)))),"f")
    X=x.astype("f")/scale
    params=[]
    for a,b in ((16,48),(48,8),(8,48),(48,16)):
        params.extend([rng.standard_normal((a,b),dtype="f")*np.float32(.65/math.sqrt(a)),
                       np.zeros(b,"f")])
    a,b,c,d,e,f,g,h=params
    first=[np.zeros_like(p) for p in params]
    second=[np.zeros_like(p) for p in params]
    init=X[rng.choice(len(X),size=256,replace=False)]
    code=np.tanh(init@a+b)@c+d
    hist=np.ones(256,"f")
    sums=code.copy()
    trace=[]
    best,chosen=math.inf,None
    for i in range(1,steps+1):
        block=X[rng.integers(len(X),size=256)]
        enc=np.tanh(block@a+b)
        z=enc@c+d
        idx=nearest(z,code)
        q=code[idx]
        dec=np.tanh(q@e+f)
        err=(dec@g+h-block)/np.float32(len(block)*16)
        dd=(err@g.T)*(1.-dec**2)
        dz=dd@e.T+.25*(z-q)/np.float32(len(block)*8)
        dh=(dz@c.T)*(1.-enc**2)
        grads=[block.T@dh,dh.sum(0),enc.T@dz,dz.sum(0),
               q.T@dd,dd.sum(0),dec.T@err,err.sum(0)]
        for p,m,r,j in zip(params,first,second,grads):
            m*=.9
            m+=.1*j
            r*=.999
            r+=.001*j*j
            p-=np.float32(.002*math.sqrt(1.-.999**i)/(1.-.9**i))*m/(np.sqrt(r)+1.e-7)
        hist*=.97
        sums*=.97
        hist+=.03*np.bincount(idx,minlength=256)
        np.add.at(sums,idx,.03*z)
        if i%80==0:
            dead=hist<.02
            sums[dead]=z[rng.integers(len(z),size=int(dead.sum()))]
            hist[dead]=1
        code=sums/np.maximum(hist[:,None],1.e-6)
        if i%80==0 or i==steps:
            state=[*params,code,scale]
            out=vae_decode(vae_encode(v,state),state)
            score=float(np.mean((v.astype("f")-out)**2))
            trace.append(score)
            if score<best:
                best=score
                chosen=[u.copy() for u in state]
    return chosen,trace

def mel_bank():
    hz=np.linspace(0,RATE/2,N//2+1)
    mel=2595*np.log10(1+hz/700)
    points=np.linspace(0,mel[-1],22)
    bank=np.maximum(0,1-np.abs(mel[:,None]-points[None,1:-1])/points[1])
    bank[0,0]=1.
    bank[-1,-1]=1.
    return (bank/bank.sum(axis=0)).astype("f"),(bank/np.maximum(bank.sum(axis=1,keepdims=True),1.e-9)).T.astype("f")

ANALYSIS,SYNTHESIS=mel_bank()

def windowed(x,width,hop):
    return np.lib.stride_tricks.sliding_window_view(x,width)[::hop]

def mel_encode(x):
    data=np.pad(x.astype("f")/32768,(STEP//2,STEP//2))
    spec=np.fft.rfft(windowed(data,N,STEP)*WINDOW)/N
    power=np.abs(spec)**2
    db=10*np.log10(np.maximum(1.e-12,power@ANALYSIS))
    return np.clip(np.rint((db+120)*255/120),0,255).astype("u1")

def mel_decode(c,seed):
    rng=np.random.default_rng(seed)
    powers=10**((c.astype("f")*(120./255)-120.)/10)
    amp=np.sqrt(powers@SYNTHESIS)*N
    phase=np.exp(1j*rng.uniform(-np.pi,np.pi,size=amp.shape)).astype("complex64")
    buf=np.zeros((len(c)+1)*STEP,"f")
    normal=np.zeros_like(buf)
    for h in range(2):
        normal[h*STEP:(len(c)+h)*STEP].reshape(len(c),STEP)[:]+=WINDOW[h*STEP:(h+1)*STEP]**2
    for _ in range(12):
        blocks=np.fft.irfft(amp*phase,n=N)*WINDOW
        buf.fill(0.)
        for h in range(2):
            buf[h*STEP:(len(c)+h)*STEP].reshape(len(c),STEP)[:]+=blocks[:,h*STEP:(h+1)*STEP]
        buf/=np.maximum(normal,.01)
        out=np.fft.rfft(windowed(buf,N,STEP)*WINDOW)
        phase=out/np.maximum(np.abs(out),1.e-10)
    return np.clip(np.rint(buf[STEP//2:-STEP//2]*32768),-32768,32767).astype("i2")

def spectral(x,y):
    def spec(z):
        frames=windowed(z.astype("f")/32768,512,256)
        return 20*np.log10(np.maximum(1.e-6,np.abs(np.fft.rfft(frames*LSD))/512))
    err=spec(x)-spec(y)
    return np.sqrt(np.mean(err**2,axis=1)).astype("d")

def compact(method,x,state,seed):
    if len(x)%STEP:
        raise ValueError("Whole acoustic hops")
    frames=x.reshape(-1,16)
    t=time.perf_counter()
    if method=="Θ-Tok compact":
        ids=theta_encode(frames,state["theta"])
    elif method=="FSQ":
        ids=scalar_encode(frames,state["levels"])
    elif method=="VQ-VAE":
        ids=vae_encode(frames,state["vae"])
    elif method=="Mel 50 Hz":
        ids=mel_encode(x)
    else:
        raise ValueError(method)
    mid=time.perf_counter()
    if method=="Θ-Tok compact":
        y=theta_decode(ids,state["theta"])
    elif method=="FSQ":
        y=scalar_decode(ids,state["levels"])
    elif method=="VQ-VAE":
        y=vae_decode(ids,state["vae"])
    else:
        y=mel_decode(ids,seed)
    t2=time.perf_counter()
    if ids.nbytes*16!=len(x):
        raise ValueError("Rate")
    return ids,y.ravel(),mid-t,t2-mid
