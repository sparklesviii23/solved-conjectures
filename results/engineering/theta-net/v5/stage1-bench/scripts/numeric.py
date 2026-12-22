# (c) 2026 Vlad-Andrei Pomirleanu
"""Independent references for the conditional factors, compiled updates and gradients."""
from itertools import product,combinations
import math
import gc
import numpy as np
import mlx.core as mx
from schur.datasets import *
from schur.observations import *
from schur.metrics import *
from schur.parity import metal,reference,delta,flatten
from schur import guards,dense,stream,large
from schur.factor import MODES,build
from audit import validate_number,validate_raw
from registration import WIDTHS,PARITY_LIMIT
from seal import ROOT,ensure,CREDIT,digest
from fitting import requests,checksum,train_step
from targets import teacher,teacher_values,uniform_pairs
import limits

SIZES_TEST=(16,17,23,25,31,32,47,61,63,64,65,67,97,127,193,257,509)
RANK_CASES=('SchurOp-8',S16,S32,'Random-16','Global-16','Random-32')
def cases_cpu():
    for task,name,n in product(TASKS,RANK_CASES,SIZES_TEST):yield task,name,n
    for n in (521,1031,2053,4099):yield 'N2',S16,n

def make_input(task,n,number):
    rng=np.random.default_rng(154+number)
    name='sample_'+str(number)
    if task=='N1':
        return chain_input(name,rng.integers(25,size=n),np.arange(n)//47,np.arange(n)%47)
    x=rng.normal(size=(n,3))*n**(1/3)
    x[1]=x[0] if number%5==1 else x[1]
    z=rng.choice([1,6,7,8,9,14],size=n)
    return points(task,name,x,z)
def bits(a,b):
    ensure(a.shape==b.shape and a.dtype==b.dtype,'Compared tensors')
    return int(np.count_nonzero(a.view('uint8')!=b.view('uint8'))) if a.tobytes()!=b.tobytes() else 0
def ppm(a,b):return relative(a,b)*1.e6

def direct(batch,c,pairs):
    # Rebuild just the requested rows. Do not construct a square graph matrix.
    n=len(batch);g,b,k=slots(c.name)
    x=batch.obs.x.astype('d');f=batch.f.astype('d')
    u=c.low[:n,:g].astype('d');v=c.low[:n,g:g+b].astype('d')
    f/=np.linalg.norm(f,axis=1)[:,None]
    def row(i):
        low=u@u[i]+(v@v[i])*(c.inverse//64==c.inverse[i]//64)
        ids=batch.near[i,:k]
        s=.5+.5*(f[ids]@f[i])
        low[ids]=.5*(s*s+np.exp(-np.sum((x[i]-x[ids])**2,axis=1)/128))
        return low
    result=[]
    for i,j in pairs:
        a=row(i);result.append([a[j],a@row(j)])
    return np.asarray(result)

def certificate(index,task,name,n):
    rng=np.random.default_rng(77317+index)
    o=make_input(task,n,index);batch=common(o)
    pairs=rng.integers(n,size=(9,2),dtype=np.int32)
    pairs[0]=[0,0];pairs[1]=[n-1,batch.near[n-1,0]]
    chart,test=build(batch,name,query=pairs,keep=True)
    ref=direct(batch,chart,pairs)
    err=ppm(test,ref);ensure(err<4.,'Restricted triangle '+str((index,err)))
    w=coupling.initial(task,13+index)
    d=fp(rng.normal(size=(n,64))/n)
    if index%7==3:d[:,1:]=0.
    y,g,restored,_=coupling.run(batch,chart,w,d,capture=True)
    original=coupling.run(batch,chart,w,probe=True)[2]
    inv=bits(original,restored)
    diff=0
    for width in WIDTHS[:-1]:
        a,b,raw,_=coupling.run(batch,chart,w,d,width=width,capture=True)
        diff+=bits(a,y)+bits(b,g)+bits(raw,restored)
    ensure(inv==diff==0,'Tile or inverse discrepancy')
    ma,mg=coupling.cpu(batch,chart,w,d,'mlx')
    pa,pg=coupling.cpu(batch,chart,w,d,'torch')
    results=[]
    for label,u,v,r,s in (('metal',y,g,ma,mg),('mlx',ma,mg,pa,pg),('torch',pa,pg,y,g)):
        row=dict(author=CREDIT,backend=label,output=ppm(u,r),gradient=ppm(v,s),
                 value=array_id(u),adjoint=array_id(v))
        ensure(max(row['output'],row['gradient'])<PARITY_LIMIT,'Backend '+str((index,label,row)))
        results.append(row)
    ensure(np.max(np.abs(original.astype('int64')))<2**25,'State range')
    return dict(author=CREDIT,index=index,n=n,task=task,name=name,input=o.fingerprint(),triangle=err,
                tile_bits=diff,inverse_bits=inv,scratch=chart.scratch,tests=results)
def comparisons():
    import torch
    torch.set_num_threads(3)
    rows=[]
    for index,(task,name,n) in enumerate(cases_cpu()):
        rows.append(certificate(index,task,name,n))
        if (index+1)%40==0:
            print('Backend cases',len(rows),guards.high_water,flush=True)
            mx.clear_cache();gc.collect()
    tests=[u for r in rows for u in r['tests']]
    return dict(author=CREDIT,rows=rows,count=len(tests),widths=list(WIDTHS),
       output=max(t['output'] for t in tests),gradient=max(t['gradient'] for t in tests),
       triangle=max(r['triangle'] for r in rows),inverse_bits=sum(r['inverse_bits'] for r in rows),
       tile_bits=sum(r['tile_bits'] for r in rows),guard=guards.receipt(),disk=limits.record())

def samples():
    yield polymer('1AON',128)
    o=atom_input('N2','1XCK',512);yield Example(o,fp(exact(o.x,o.q)))
    yield qm9(data.records('R2','train')[0],0,'train')
    o=atom_input('N3b','1AON',512);t=teacher(o);bank=uniform_pairs(512,8192,55)
    yield Example(o,teacher_values(t,*bank.T),bank)
def evaluation_examples():
    yield polymer('3WU2',128)
    o=atom_input('N2','halite',512);yield Example(o,fp(exact(o.x,o.q)))
    yield qm9(data.records('R2','val')[0],0,'val')
    o=atom_input('N3b','3WU2',512);t=teacher(o);bank=uniform_pairs(512,4096,701)
    yield Example(o,teacher_values(t,*bank.T),bank)
def projected():
    import torch
    torch.set_num_threads(3)
    rows=[];stress=[]
    for e,check in zip(samples(),evaluation_examples()):
        t=e.obs.task;train=view(common(e.obs),S16);v=view(common(check.obs),S16)
        q,y,_=requests(check,v,168)
        opt=AdamW(variables(start(S16,t,13)))
        for updates in (0,160):
            if updates:
                for k in range(updates):
                    qs,ys,_=requests(e,train,168+k)
                    train_step(train,opt,qs,ys,.00028)
                qa,ya,_=requests(e,train,168)
                prediction=metal(train,opt.w,qa,ya)
                for backend in ('mlx','torch'):
                    ref=reference(train,opt.w,qa,ya,backend)
                    stress.append(dict(delta(prediction,ref),task=t,backend=backend,updates=updates,
                                       gradient_norm=float(np.linalg.norm(prediction[1])),cost=prediction[2]))
            for linear in (False,True):
                d=mx.array(fp(np.random.default_rng(715).normal(size=(len(y),outputs(t)))/len(y))) if linear else y
                a=metal(v,opt.w,q,d,linear)
                for width in WIDTHS[:-1]:
                    b=metal(v,opt.w,q,d,linear,width)
                    ensure(bits(a[0],b[0])+bits(a[1],b[1])==0,'Combined tile agreement')
                for backend in ('mlx','torch'):
                    ref=reference(v,opt.w,q,d,backend,linear)
                    row=dict(delta(a,ref),task=t,backend=backend,linear=linear,updates=updates)
                    print('Projection',t,updates,linear,backend,round(row['output'],3),round(row['gradient'],3),flush=True)
                    rows.append(row)
        gc.collect();mx.clear_cache()
    return dict(author=CREDIT,rows=rows,repeated_fit=stress,guard=guards.receipt(),disk=limits.record())

def scramble():
    # Coordinates are permuted before construction of the sequence object.
    rng=np.random.default_rng(1083)
    def sources():
        for key in ('1AON','1XCK','3WU2'):
            z,c,j,x=polymer_fields(key);yield key,(z,c,j,x)
        for key in ('R1','Scratch'):
            e=data.records(key,'train')[0]
            x=fp(e['X']);n=len(x)
            yield key,(20+ix(e['feats'][:,:4].argmax(1)),np.zeros(n,'i'),np.arange(n),x)
    result=[]
    for key,(z,c,j,x) in sources():
        n=min(128,len(x));p=x.copy();p[:n]=rng.permutation(p[:n])
        left=polymer(key,n,fields=(z,c,j,x));right=polymer(key,n,fields=(z,c,j,p))
        ensure(array_id(left.ref)!=array_id(right.ref),'Distinct positions')
        first,second=common(left.obs),common(right.obs)
        ensure(first.fingerprint()==second.fingerprint(),'Scramble input')
        points=uniform_pairs(n,min(512,n*(n-1)//2),483)
        for name in families('N1'):
            v=view(first,name);u=view(second,name)
            if name in MODES:ensure(v.chart.stamp()==u.chart.stamp(),'Scramble factor')
            for a,b in zip(u.fields,v.fields):
                if a is not None:ensure(bits(np.asarray(a),np.asarray(b))==0,'Scramble features')
            w=variables(start(name,'N1',13))
            q,r=query(v,*points.T),query(u,*points.T)
            xp=predict(v,w,q,precision_for(name));yp=predict(u,w,r,precision_for(name))
            mx.eval(xp,yp)
            diff=bits(fp(xp),fp(yp))+sum(bits(np.asarray(a),np.asarray(b)) for a,b in zip(q,r))
            ensure(diff==0,'Coordinate dependence')
            result.append(dict(author=CREDIT,source=key,model=name,n=n,scramble_bits=diff,shared=first.fingerprint(),output=array_id(fp(xp))))
        gc.collect();mx.clear_cache()
    return result

def actual_models():
    rows=[]
    for e in samples():
        batch=common(e.obs);task=e.obs.task;mark=batch.fingerprint();shared=e.obs.fingerprint()
        fixed=None
        for name in families(task):
            v=view(batch,name);validate_raw(v,shared,mark)
            q,y,bytes_=requests(e,v,168);dt=precision_for(name)
            mark_q=digest([array_id(fp(y)),digest(bytes(bytes_)),*[array_id(np.asarray(t)) for t in q[:3]]])
            fixed=fixed or mark_q
            ensure(mark_q==fixed,'Matched query features and targets')
            init=start(name,task,13);w=variables(init);count=sum(t.size for t in init.values())
            validate_number(task,name,count,0)
            p=fp(predict(v,w,q,dt));h,z=encoded(v,w,dt)
            from schur.execute import cast_query,cast_weights
            dtype=PRECISION[dt]
            direct=project(name,task,cast_weights(w,dtype),h,z,v.fields[3].astype(dtype),cast_query(q,dtype))
            drift=ppm(p,fp(direct));ensure(drift<1. or (dt=='bf16' and drift<10000.),'Head projection '+str((name,task,drift)))
            val,g=gradient(v,w,q,y,dt);mx.eval(val,g)
            ensure(set(g)==set(w) and all(t.shape==w[k].shape and bool(mx.all(mx.isfinite(t))) for k,t in g.items()),
                   'Every gradient has the parameter shape')
            opt=AdamW(w);gn=opt.step(g,.0001);mx.eval(gn,opt.w)
            ensure(float(gn)>0 and checksum(opt.w)!=checksum(w) and np.isfinite(float(val)),'Real update')
            validate_raw(v,shared,mark)
            rows.append(dict(author=CREDIT,task=task,model=name,parameters=count,controls=0,batch=mark,request=fixed,
                             loss=float(val),raw_ppm=drift,projection=array_id(p)))
            del w,g,opt,v,z,h,val;mx.clear_cache()
    return rows

def objective_checks():
    result=[]
    for n in (16,31,32,33,65,123):
        t=np.array(list(combinations(range(n),3)),dtype='i')
        q=np.arange(n);h=q*(2*n-1-q)//2;i,j,k=t.T
        d=np.random.default_rng(59).uniform(2,22,n*(n-1)//2).astype('f')
        a,b,c=d[h[i]+j-i-1],d[h[i]+k-i-1],d[h[j]+k-j-1]
        expected=int(np.sum((a>b+c)|(b>a+c)|(c>a+b)))
        ensure(violations(d,n)==expected,'Exact triangle count')
        z=np.random.default_rng(n)
        logits=z.integers(-4,5,size=len(d)).astype('f');target=z.integers(0,3,size=len(d),dtype=np.uint8)
        rank=ranking(logits,target,n);use=target<2
        order=np.argsort(-logits[use],kind='stable')
        hits=target[use][order];at=logits[use][order]
        groups=np.flatnonzero(np.r_[at[:-1]!=at[1:],True])
        pos=np.cumsum(hits,dtype='d')[groups]
        ap=float(np.sum((pos/(groups+1))*np.diff(np.r_[0,pos]))/max(pos[-1],1.))
        ensure(abs(rank['auprc']-ap)<1.e-12 and rank['top_l']==hits[:n].mean() and
               rank['top_fifth']==hits[:n//5].mean(),'Tie groups')
        result.append(dict(author=CREDIT,n=n,violations=expected,ap=ap))
    o=atom_input('N2','silica',67)
    x=o.x.astype('d');q=o.q.astype('d');y=exact(x,q)
    eps=.0001;diff=[]
    for seed in range(8):
        d=np.random.default_rng(seed).normal(size=x.shape);d/=np.linalg.norm(d)
        energy_at=lambda a:.5*float(q@exact(x+a*d,q)[:,0])
        value=(energy_at(eps)-energy_at(-eps))/(2*eps)
        diff.append(abs(value+np.sum(d*y[:,1:])))
    ensure(max(diff)<1.e-8,'Physical force derivative')
    return dict(author=CREDIT,rank=result,force=max(diff))

def isolation():
    a=scramble();b=actual_models();c=objective_checks()
    return dict(author=CREDIT,scramble=a,models=b,metrics=c,guard=guards.receipt(),disk=limits.record())

def row_batches():
    checks=[]
    for name in (*BASE,STANDARD):
        e=atom_input('N2','silica',197)
        v=view(common(e),name);w=variables(start(name,'N2',29));y=mx.array(fp(exact(e.x,e.q)))
        p=fp(predict(v,w));val,g=gradient(v,w,(),y);mx.eval(val,g)
        methods=['pair'] if name in (DENSE,MIX) else ['fixed'] if name==STANDARD else ['row','domain']
        for route in methods:
            if route=='pair':
                z=dense.forward(v,w,'fp32',56)
                alt=fp(predict(v,w,states=z))
                cost,other=dense.training(v,w,(),y,'fp32',63)
            else:
                fn={'fixed':stream.standard,'row':stream.run,'domain':large.spatial if name==VECTOR else large.whole}[route]
                alt=fp(fn(v,w,'fp32',span=97));cost,other=fn(v,w,'fp32',y,span=97)
            mx.eval(cost,other)
            a=ppm(alt,p);b=ppm(flatten(other),flatten(g))
            ensure(max(a,b)<5.,'Compiled slicing '+str((name,a,b)))
            checks.append(dict(author=CREDIT,name=name,route=route,output=a,gradient=b))
        del p,g,v,w;gc.collect();mx.clear_cache()
    return dict(author=CREDIT,rows=checks,guard=guards.receipt(),disk=limits.record())
