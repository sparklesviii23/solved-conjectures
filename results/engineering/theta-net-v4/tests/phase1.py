# (c) 2026 Vlad-Andrei Pomirleanu
"""Real development records only. All selection and test output is enrolled together."""
import copy,math,time,json,os
import numpy as np
from pathlib import Path
from scipy import linalg
from scipy.spatial.distance import pdist
from theta4.core import *
from theta4.training import *
from theta4 import metrics
import limits
from checks import *
from seal import data_check
from custody import verify as historical

def announce(*v):print(*v,flush=True)
def reject_cases(g):
    labels=[]
    def reject(label,f,*args):
        try:f(*args)
        except (ValueError,TypeError,ArithmeticError,AssertionError,KeyError):labels.append(label);return
        raise AssertionError('Accepted alteration '+label)
    values=[1.]*182
    valid_banks(values)
    for i in range(len(values)):
        a=values.copy();a[i]=0.
        reject(f'gradient/absent/{i}',valid_banks,a)
        a[i]=float('nan')
        reject(f'gradient/nonfinite/{i}',valid_banks,a)
    src=read('protocol/sources.json')
    table={f[5:]:h for h,f in (s.split('  ',1) for s in Path('protocol/data_manifest.sha256').read_text().splitlines()) if f.startswith('data/')}
    verify_sources(src,table)
    for k in sorted(table):
        altered=dict(table);altered[k]='0'*64
        reject('raw/fingerprint/'+k,verify_sources,src,altered)
        dropped=dict(table);del dropped[k]
        reject('raw/missing/'+k,verify_sources,src,dropped)
    for key,value in dict(author='',checks=0,denied=1,charge_usd=.01,offline=False,rss_peak=0,
                          combined_peak=RAM,stop=RAM+1,active_with_cache_peak=-1).items():
        reject('memory/'+key,check_guard,dict(g,**{key:value}))
    for key,value in dict(author='',free=FLOOR-1,workspace=DISK+1,data=CACHE+1,resident=RAM).items():
        reject('storage/'+key,disk_check,dict(limits.record(),**{key:value}))
    base=np.zeros((16,64),'f');r=np.zeros((2,10),'H');k=np.zeros(16,'H')
    Frame(base,base,r,k)
    for i in range(10):
        bad=r.copy();bad[1,i]=16 if i<6 else 20
        reject(f'route/{i}',Frame,base,base,bad,k)
    reject('code/range',Frame,base,base,r,k+4096)
    reject('frame/layout',Frame,base,base[:,::-1],r,k)
    reject('frame/precision',Frame,base.astype('d'),base,r,k)
    reject('tag/duplicate',check_labels,labels+labels[:1])
    reject('tag/short',check_labels,labels[:324])
    reject('metric/negative',edges,[1],[0],-1.,1.)
    reject('mass/negative',edges,[1],[0],1.,-1.)
    check_labels(labels)
    return labels
def germ_certificate(o):
    v=prepare(o,True);chart0=v.chart
    e=chart0.sites
    idx=np.arange(len(e))
    near=chart0.neighbours
    for t in range(4):
        k=near[:,t];valid=k>=0
        if t:
            ensure(np.all(k[valid]>near[valid,t-1]),'Neighbour ordering')
        ensure(np.all((near[k[valid]]==idx[valid,None]).any(1)),'Nonreciprocal pair')
    # Reconstruct the unnormalized butterfly independently in column-major batches.
    u=np.zeros((len(e),8,32),'f')
    u[:,0]=e
    for j in range(4):
        k=near[:,j];use=k>=0
        u[use,1]+=e[k[use]]
    den=(near>=0).sum(1)
    u[:,1]/=np.maximum(den,1).astype('f')[:,None]
    u[:,1]-=e;u[den==0,1]=0.
    for j in range(6):
        u[:,j+2]=e-.5*(e[np.maximum(idx-(1<<j),0)]+e[np.minimum(idx+(1<<j),len(e)-1)])
    q=u.reshape(-1,64,4)
    for k in (1,2,4,8,16,32):
        s=q.reshape(len(u),-1,2,k,4)
        l=s[:,:,0].copy();r=s[:,:,1].copy()
        s[:,:,0]=l+r;s[:,:,1]=l-r
    q*=.125
    scale=2.**np.ceil(np.log2(np.maximum(abs(q).max((1,2))/127.,2.**-22)))
    expected=np.rint(q/scale[:,None,None]).astype('int8').transpose(0,2,1)
    actual=chart0.germs[:,:256].view('int8').reshape(-1,4,64)
    got=chart0.germs[:,256:].copy().view('float16').reshape(-1)
    errors=int(np.count_nonzero(expected!=actual)+np.count_nonzero(got!=scale))
    site=np.flatnonzero(near[:,0]>=0)
    # Check the NEON integer contractions embedded in the residual frame.
    gram=np.zeros((len(e),4,4),'f')
    for j in range(4):
        i=np.flatnonzero(near[:,j]>=0);b=near[i,j]
        exact=actual[i].astype('i')@actual[b].astype('i').transpose(0,2,1)
        ensure(abs(exact).max()<=64*127**2,'Integer bound')
        gram[i]+=exact.astype('f')*(scale[i]*scale[b]/64.)[:,None,None]
    gram/=np.maximum(1,den).astype('f')[:,None,None]
    mismatch=int(np.count_nonzero(gram.reshape(len(e),16)!=chart0.frame.m[:,48:]))
    ensure(errors+mismatch==0,'Integer spectral germ')
    return dict(author=CREDIT,sites=len(e),bytes_per=258,words=len(e)*256,bit_errors=errors,
                max_int_error=mismatch,bound=64*127**2,diagonal=v.chart.stats['residual'])
def tangent(s,w,label):
    t=time.perf_counter()
    a=metal(s.chart.frame,w,label,capture=True)
    if not np.all(blocks(a.g)>0.):raise ArithmeticError("Dormant block")
    h,wout=a.preceding,w[LINEAR:DICT].reshape(64,3)
    routes=np.repeat(s.chart.frame.route[:,9],8)[:len(h)]
    tables=[]
    for gate in range(20):
        rows=np.flatnonzero(routes==gate)
        u=h[rows].astype('d')
        t0=(a.hidden[rows].astype('d')-u)/.375
        v=.375*(1.-t0*t0)[:,:,None]*wout[None,:,:]
        J=np.einsum('ib,ica->iabc',u,v).reshape(len(u)*3,-1)
        B=J.T@J
        del J
        ev=linalg.eigvalsh(B,check_finite=False,driver='evd',overwrite_a=True)
        del B
        rank=int(np.count_nonzero(ev>ev[-1]*1.e-12))
        tables.append(dict(gate=gate,sites=len(rows),rank=rank,singular_min=math.sqrt(max(0.,ev[0])),
             singular_max=math.sqrt(ev[-1]),condition_ratio=math.sqrt(max(0.,ev[0])/ev[-1])))
        if gate%5==4:announce('Tangent blocks',gate+1,'rank',sum(v['rank'] for v in tables))
    return dict(author=CREDIT,sites=len(h),blocks=tables,sum=sum(v['rank'] for v in tables),seconds=time.perf_counter()-t,
          trainable=NW,relative_threshold=1.e-6,gradients=blocks(a.g).tolist(),state=digest(w))
def invariant(o,r,w,raw_step=False):
    v=prepare(o)
    x,details=predict(v,THETA,w)
    if o.tag=='M2':
        p,example,_=chromatin.fish(o,'train')
        truth=example[21][1]
    else:truth=r.x
    saved=truth.copy()
    random=np.random.default_rng(9075)
    truth[:]=truth[random.permutation(len(truth))]*-1.
    changed=digest(truth)!=digest(saved)
    z=prepare(o)
    y,again=predict(z,THETA,w)
    truth[:]=saved
    output=dict(author=CREDIT,sites=len(v),reference_rows=len(saved),independent=changed,
       same_frame=v.chart.frame.stamp()==z.chart.frame.stamp(),raw_equal=details['raw']==again['raw'],
       changed=int(np.count_nonzero(x.view('u4')!=y.view('u4'))),output=digest(x),
       chart=v.chart.stats)
    del z
    ensure(changed and output['same_frame'] and not output['changed'] and output['raw_equal'],'Coordinate scramble')
    return output,v
def stress_cases(o,s):
    n=min(len(o),4096)
    q=join(o.local,o.far)
    p=q.select((q.a<n)&(q.b<n))
    if not len(p):raise ArithmeticError("Sparse restriction")
    rows=[]
    for width in (2,4,8,16):
        g=ids(np.arange(n)//width)
        rows.append(dict(hierarchy.witness(s.base[:n],p,g),task=o.tag,width=width))
    return rows
def bits(f,w,probe=False):
    primary=metal(f,w,None)
    changed=0
    for width in (64,1024,4096):
        value=metal(f,w,width=width)
        changed+=int(np.count_nonzero(primary.y.view('u4')!=value.y.view('u4')))
    return changed
def parity(s,ref,w):
    f=s.chart.frame;t=train_target(s,ref)
    a=Adam(w)
    rows=[];tile=inverse=repeat=0;fixtures=[]
    for step in range(161):
        if step in (0,160):
            for n in (16,257,1031,4099,8255):
                v=f.tile(0,n)
                res=metal(v,a.w,t[:n],capture=True)
                init0=initial_words(v,a.w)
                inverse+=int(np.count_nonzero(init0!=res.words))
                again=metal(v,a.w,t[:n])
                repeat+=int(np.count_nonzero(res.g.view('u4')!=again.g.view('u4'))+np.count_nonzero(res.y.view('u4')!=again.y.view('u4')))
                for width in (64,1024,4096):
                    cmp=metal(v,a.w,t[:n],width,capture=True)
                    tile+=int(np.count_nonzero(res.y.view('u4')!=cmp.y.view('u4')))
                    inverse+=int(np.count_nonzero(init0!=cmp.words))
                for label in ('torch','mlx'):
                    other=cpu(v,a.w,t[:n],label)
                    rows.append(dict(author=CREDIT,sites=n,step=step,backend=label,output=relative(res.y,other.y),
                        gradient=relative(res.g,other.g),state=digest(a.w)))
                if n==1031:
                    fixtures.append((step,dict(x=v.x,m=v.m,route=v.route,code=v.code,w=a.w.copy(),target=t[:n],y=other.y,g=other.g)))
        if step<160:
            first=(step%16)*2048
            a.apply(metal(f.tile(first,2048),a.w,t[first:first+2048]).g)
    return rows,tile,inverse,repeat,a.w,fixtures

def units(s,r,w,w160):
    t=train_target(s,r)
    f=s.chart.frame
    labels=[];peaks={key:[0.,0.] for key in ('metal','mlx','torch')}
    for k in range(672):
        n=16+(k*71)%251
        h=8*((k*1033)%((len(f)-256-16)//8))
        g=f.tile(h,n);target=t[h:h+n]
        coeff=w160 if k%2 else w
        v=metal(g,coeff,target,width=(64,1024,4096)[k%3],capture=True)
        a=cpu(g,coeff,target,'torch')
        b=cpu(g,coeff,target,'mlx')
        ensure(np.array_equal(initial_words(g,coeff),v.words),'Integer return')
        # Each arithmetic system faces a separate reference and the same measured observations.
        for key,p,q in (('metal',v,a),('mlx',b,v),('torch',a,b)):
            u=relative(p.y,q.y);z=relative(p.g,q.g)
            ensure(max(u,z)<1.e-5 and np.linalg.norm(p.g)>0.,'Differential '+str((key,n,h,u,z)))
            peaks[key]=[max(peaks[key][0],u),max(peaks[key][1],z)]
            labels.append(f'{key}/surface/{h}/{n}/'+('fitted' if k%2 else 'initial'))
        if (k+1)%168==0:announce('Arithmetic cases',len(labels))
    ensure(len(set(labels))==len(labels),'Unit repetition')
    return labels,peaks
def competitors(s,r):
    mx.set_default_device(mx.gpu)
    result={};rotation=np.array([[0.,1.,0.],[0.,0.,-1.],[1.,0.,0.]],'f')
    target=train_target(s,r)
    for name in FAMILIES[:-1]:
        w=initial(name,13);view=make_view(name,s)
        ix=slice(0,255)
        small=View(view.u[ix],view.x[ix],None if name in PAIRS else np.where(view.near[ix]<255,view.near[ix],-1).astype('i'),view.unit)
        a=gradient(name,small,w,target[ix])
        b=infer(name,small,w)
        ensure(relative(b.y,a.y)<1.e-5,'Evaluation agreement')
        live={k:float(np.linalg.norm(v)) for k,v in unpack(name,a.g).items()}
        ensure(min(live.values())>0.,'Competitor support')
        case=dict(author=CREDIT,agreement=relative(b.y,a.y),coefficients=len(w),gradients=live)
        if name in (EQUI,VECTOR):
            z=View(small.u,vec(small.x@rotation),small.near,small.unit)
            c=infer(name,z,w)
            case['equivariance']=relative(c.y,b.y@rotation)
            ensure(case['equivariance']<1.e-5,'Vector transformation')
        if name==GEO:
            case['stream']=relative(a.y,infer(name,small,w,chunk=64).y)
            ensure(case['stream']<1.e-5,'Attention reduction')
        result[name]=case
    return result
def heap_tests(s):
    mx.set_default_device(mx.gpu);mx.clear_cache()
    out={}
    for name in PAIRS:
        n=ceiling(name);v=make_view(name,s);w=initial(name,53)
        q,t=pair_fields(unpack(name,mx.array(w)),v.data(slice(0,n)))
        mx.eval(q,*t)
        x,ok=native_pair(name,n,t)
        y=pair_finish(unpack(name,mx.array(w)),q,mx.array(x));mx.eval(y)
        ensure(np.isfinite(np.asarray(y)).all(),'Pair ceiling output')
        _,no=native_pair(name,n+1)
        ensure(no['allocation_failed'] and not ok['allocation_failed'],'Pair ceiling')
        out[name]=dict(author=CREDIT,n=n,ok=ok,next=no,coordinates=digest(np.asarray(y)))
    return out
def orientation_witness():
    # The direction test uses a physical covalent trace. Reference values serve
    # only as inputs to this isolated algebraic check.
    o,r=next(development('R1','train'))
    x=r.x.astype('d')
    u=o.meta['contour']
    t=chirality.antisymmetric(u)
    f,g=chirality.volume_gradient(x,t)
    dx=np.random.default_rng(763).normal(size=x.shape)
    h=1.e-4
    exact=float(np.sum(dx*g))
    numeric=(chirality.volume_gradient(x+h*dx,t)[0]-chirality.volume_gradient(x-h*dx,t)[0])/(2*h)
    rot=np.array([[0.,0.,1.],[1.,0.,0.],[0.,1.,0.]])
    transformed=x@rot+np.array([9.,2.,-17.])
    rotation=abs(chirality.volume_gradient(transformed,t)[0]-f)
    inversion=abs(chirality.volume_gradient(-x,t)[0]+f)
    local=abs(chirality.parity(o,x)+chirality.parity(o,-x))
    error=abs(exact-numeric)/max(abs(exact),abs(numeric),1.e-8)
    ensure(max(rotation,inversion,local)<1.e-8 and error<1.e-5,'Covalent volume differential')
    ensure(len(o.meta['quad'])==len(o)-3 and np.all(o.meta['posterior']>.85),'Covalent support')
    s=prepare(o)
    x,info=correct(s,np.zeros_like(s.base))
    ensure(len(info['energies'])==len(info['initial'])==8,'Orientation coverage')
    records={(v[1],v[2]) for v in info['initial']}
    ensure(records=={(i,s) for i in range(4) for s in (-1,1)},'Paired posterior')
    return dict(author=CREDIT,sites=len(o),proper_error=rotation,mirror_error=inversion,local_error=local,
                gradient_relative=error,quadruples=len(o)-3,orientations=len(records),cross_votes=len(o.meta['posterior']))
def execute():
    if LOCK.exists():raise PermissionError("Existing enrollment")
    rulebook()
    import gc
    data=data_check()
    surface_check(files())
    w=initial(THETA,13)
    corruptions=reject_cases(guards.receipt())
    announce('Corruption traps',len(corruptions))
    # Measure the two-buffer limit in a clean process before larger
    # development acquisitions increase the conservative resident peak.
    o,r=next(development('M4','train',False));s=prepare(o)
    heaps=heap_tests(s)
    announce('Bounded heaps measured')
    del o,r,s
    mx.clear_cache();gc.collect()
    covalent=orientation_witness()
    stress=[];scramble={};extra=0
    for tag in TASKS:
        o,r=next(development(tag,'train',tag=='M4'))
        scramble[tag],s=invariant(o,r,w)
        stress+=stress_cases(o,s)
        announce('Scramble',tag,len(o),scramble[tag]['changed'])
        if tag=='M4':
            extra+=bits(s.chart.frame,w)
            million=full_step(s,r,w,True)
            announce('Full training step',million['step_s'],million['active'],million['live_blocks'])
        if tag=='M3':lattice=germ_certificate(o)
        del o,r,s
        gc.collect()
    o,r=next(development('M4','train',False));s=prepare(o)
    d0=metrics.separation(s.base[:2048],r.x[:2048])
    d1=float(np.sqrt(np.mean((pdist(s.base[:2048])-pdist(r.x[:2048]))**2)))
    ensure(abs(d0-d1)<1.e-5,'Pair sum')
    competitors0=competitors(s,r)
    rows,tile,inverse,repeat,fitw,fixtures=parity(s,r,w)
    announce('Maximum relative discrepancy',max(max(row['gradient'],row['output']) for row in rows))
    tests,peaks=units(s,r,w,fitw)
    mx.clear_cache()
    rank=tangent(s,w,train_target(s,r))
    for step,fixture in fixtures:save_npz(QUAL.parent/f'sm75_{step}.npz',**fixture)
    q=dict(author=CREDIT,source=source_id(),data=data,controls=census(),units=tests,unit_count=len(tests),maxima=peaks,
       corruptions=corruptions,steps=160,parity=rows,tile_errors=tile+extra,inverse_errors=inverse,repeat_errors=repeat,
       scramble=scramble,orientation=covalent,million=million,rank=rank,lattice=lattice,stress=stress,heaps=heaps,competitors=competitors0,
       separation=dict(author=CREDIT,stream=d0,direct=d1),guard=guards.receipt(),storage=limits.record())
    q['pass']=True
    qualify(q)
    record(QUAL,q)
    qualify(read(QUAL))
    surface_check(files())
    announce('Qualification passed',source_id())
    return q
