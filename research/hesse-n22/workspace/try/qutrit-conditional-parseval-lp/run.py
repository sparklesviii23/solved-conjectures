"""Finite master plus batched stochastic separation. All computed LP values are float."""
import argparse,itertools,json,time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import torch as T
from features import rows,properties,indices,outer,trace,COST
HERE=Path(__file__).resolve().parent
SIZES=(4,5,6,7,8,9,10,12)
def scalar(x): return x.detach().cpu().numpy()
def solve(data,bounds,active=()):
    A=data[:,:len(bounds)]
    loss=data[:,-1]
    sel=np.unique(np.r_[np.arange(0,len(data),max(1,len(data)//180)),np.array(active,int)])
    for iteration in range(120):
        r=linprog(np.eye(1,len(bounds))[0],A_ub=A[sel],b_ub=-loss[sel],bounds=bounds,method='highs-ds')
        if not r.success: raise RuntimeError(r.message)
        err=A@r.x+loss
        if err.max()<2e-7: break
        new=np.flatnonzero(err>5e-8)
        sel=np.union1d(sel,new[np.argsort(err[new])[-160:]])
    else: raise RuntimeError(f'Finite master residual {err.max()}, max multiplier {abs(r.x).max()}, rows {len(sel)}/{len(data)}')
    dual=-r.ineqlin.marginals
    mask=dual>1e-10
    ia=sel[mask]
    assert abs(dual[mask]@loss[ia]-r.fun)<1e-6
    return r.x,ia,dual[mask]

def draw(z):
    G=z[...,0,:]+1j*z[...,1,:]
    U=T.linalg.qr(G,mode='reduced').Q
    c=(U.abs()**2).sum(-1)
    R=U/c.sqrt()[...,None]
    Q=T.eye(3,dtype=R.dtype,device=R.device)-outer(R)
    b=z[...,2,:]+1j*z[...,3,:]
    h=z[...,4,:]+1j*z[...,5,:]
    # Two projected factors permit strongly anisotropic and full-rank costs.
    Y=Q@(outer(b)+.12*outer(h))@Q
    Y=Y/(c*trace(Y)).sum(-1)[:,None,None,None]
    return c,R,Y

class Master:
    def __init__(self,rule,mode,names,free):
        self.rule,self.mode=rule,mode
        self.bounds=[(0,None)]+[(None,None)]*free+[(0,None)]*(len(names)-free-1)
        self.bounds[names.index('cost cut') if rule=='Core-4' else names.index('flag theorem')]=(0,0)
        self.bounds[names.index('plane (1-t) B')]=(0,0)  # Exact difference of B and t B.
        self.names=names
        self.parts=[];self.keys=[];self.active=[];self.pre=None
    def add(self,mat,keys):
        self.parts.append(np.column_stack([mat[:,:-2],mat[:,-2 if self.rule=='Core-4' else -1]]))
        self.keys.extend(keys)
    def fit(self):
        self.data=np.concatenate(self.parts)
        self.x,self.active,self.dual=solve(self.data,self.bounds,self.active)
        self.parts=[self.data]
        return self.x[0]
    def dump(self,path,casebook):
        sel=self.active
        label=[self.keys[j] for j in sel]
        np.savez_compressed(path,rows=self.data[sel],weights=self.dual,multipliers=self.x,
                 bounds=np.array([(-np.inf if l is None else l,np.inf if h is None else h) for l,h in self.bounds]),
                 names=self.names,labels=[json.dumps(k) for k in label])
        used={k[0] for k in label}
        payload={case:casebook[case] for case in sorted(used)}
        path.with_suffix('.json').write_text(json.dumps(payload))

def pack(c,R,Y):
    return {'c':c.tolist(),'R':[R.real.tolist(),R.imag.tolist()],'Y':[Y.real.tolist(),Y.imag.tolist()]}
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--device',choices=('cpu','cuda'),default='cpu')
    parser.add_argument('--rounds',type=int,default=10)
    parser.add_argument('--batch',type=int,default=32)
    parser.add_argument('--gate-only',action='store_true')
    parser.add_argument('--output',default='cpu')
    args=parser.parse_args()
    out=HERE/args.output
    out.mkdir(exist_ok=True)
    T.set_num_threads(1)
    dev=T.device(args.device)
    hw=T.cuda.get_device_name() if dev.type=='cuda' else 'CPU'
    if dev.type=='cuda' and '6000' not in hw: raise RuntimeError(hw)
    print('float hardware',hw,T.__version__,flush=True)
    f=np.load(HERE/'cases.npz')
    mem=json.loads((HERE/'membership.json').read_text())
    casebook={}
    def sample(name):
        c,R,Y=[f[name+'.'+v] for v in ('c','R','Y')]
        casebook[name]=pack(c,R,Y)
        tensors=[T.as_tensor(v,device=dev)[None] for v in (c,R,Y)]
        flag=int(f[name+'.flag'])
        mat,summed,w,names,free=rows(*tensors,flag=None if flag<0 else flag)
        A=scalar(mat[0]); expect=scalar(w[0])@A
        assert abs(expect[0]+1)<1e-7 and np.max(abs(expect[1:1+free]))<2e-7
        assert min(expect[1+free:-3])>-1e-7
        idx=indices(len(c),dev)
        return [A,scalar(summed[0])],[scalar(idx[1]).tolist(),idx[4]],names,free
    flags=['tet-Core-4','trine-Core-4','tet-G1','trine-G1']
    named=[sample(name) for name in flags]
    names,free=named[0][2:]
    modes=['ordered','summed']
    masters=[Master(rule,m,names,free) for rule in ('Core-4','G1') for m in range(2)]
    def include(master,name,samp):
        m=master.mode
        master.add(samp[0][m],[(name,*k) for k in samp[1][m]])
    gate={}
    for master in masters[:2]:
        for name,sa in zip(flags,named):include(master,name,sa)
        gate_bounds=master.bounds.copy()
        for col in range(1,len(names)):
            if gate_bounds[col]==(None,None): gate_bounds[col]=(-1,1)
        vanilla=gate_bounds.copy()
        vanilla[names.index('flag theorem')]=(0,0)
        data=np.concatenate(master.parts)
        tau=solve(data,vanilla)[0][0]
        gate[modes[master.mode]]={'without_embedding':tau,'with_embedding':solve(data,gate_bounds)[0][0]}
        assert max(tau,gate[modes[master.mode]]['with_embedding'])<=1/12+1e-7
    print('float gate',gate,flush=True)
    (out/'gate.json').write_text(json.dumps(gate,indent=2))
    if args.gate_only:return
    old_ids=f['old_ids']
    oldrows={master.rule:[] for master in masters[::2]}
    admitted=[]
    for case in range(48):
        name='pool'+str(case)
        sa=sample(name)
        valid=mem[name][0]>=COST+1e-8
        if valid:admitted.append(case)
        for master in masters:
            if master.rule=='G1' and not valid:continue
            include(master,name,sa)
            if master.mode==1:
                for cid,*labels in old_ids.tolist():
                    if cid==case:oldrows[master.rule].append(sa[0][1][sa[1][1].index(tuple(labels))])
    old={}
    for master in masters[1::2]:
        items=oldrows[master.rule]
        if items:
            arr=np.array(items)
            lp=np.column_stack([arr[:,:-2],arr[:,-2 if master.rule=='Core-4' else -1]])
            old[master.rule]=[len(items),float(solve(lp,master.bounds)[0][0])]
        else:old[master.rule]=[0,None]
    print('float archived nine rows',old,flush=True)
    def label(m):return m.rule+'-'+modes[m.mode]
    pool_only={label(m):m.fit() for m in masters}
    # Replay every archived row in its own rule and pivot convention.
    # Retain exact old coefficient bytes for the old columns (SVD gauges can vary at degeneracies).
    seed_only={}
    for master in masters:
        source=HERE/'seed20'/label(master)
        archived=np.load(source.with_suffix('.npz'))
        old_names=archived['names'].tolist()
        oldcols=[names.index(s) for s in old_names]
        book=json.loads(source.with_suffix('.json').read_text())
        cache={}
        additions=[]
        for oldrow,label_text in zip(archived['rows'],archived['labels']):
            key,*idx=json.loads(str(label_text))
            if key not in cache:
                item=book[key]
                c=np.array(item['c'])
                R,Y=[np.array(item[v][0])+1j*np.array(item[v][1]) for v in ('R','Y')]
                flag=len(c)-1 if key.startswith(('tet-','trine-')) else None
                A,B,_,_,_=rows(*(T.as_tensor(v,device=dev)[None] for v in (c,R,Y)),flag=flag)
                ix=indices(len(c),dev)
                ids=scalar(ix[1]).tolist() if master.mode==0 else ix[4]
                cache[key]=(scalar((A,B)[master.mode][0]),{tuple(t):n for n,t in enumerate(ids)})
                casebook['archive-'+key]=item
            mat,lookup=cache[key]
            row=mat[lookup[tuple(idx)]].copy()
            row[oldcols]=oldrow[:-1]
            row[-2 if master.rule=='Core-4' else -1]=oldrow[-1]
            master.add(row[None],[('archive-'+key,*idx)])
            additions.append(master.parts[-1])
        seed_only[label(master)]=float(solve(np.concatenate(additions),master.bounds)[0][0])
    pre={label(m):m.fit() for m in masters}
    print('float initial',pre,flush=True)
    history=[]
    def save():
        (out/'results.json').write_text(json.dumps(dict(hardware=hw,torch=T.__version__,gate=gate,old=old,accepted=admitted,pool_only=pool_only,seed_only=seed_only,pre=pre,
              history=history,post={label(m):m.x[0] for m in masters}),indent=2))
        for m in masters:m.dump(out/(label(m)+'.npz'),casebook)
    save()
    for rnd in range(args.rounds):
        violations=[-np.inf]*4
        counts=[0]*4
        for n in SIZES:
            gen=T.Generator(device=dev).manual_seed(774101+100*n+rnd)
            def gauss(shape):return T.randn(shape,generator=gen,device=dev)
            z=gauss((args.batch,n,6,3))
            def evaluate(z):
                c,R,Y=draw(z)
                ordered,summed,_,_,_=rows(c,R,Y)
                admitted=properties(c,R,Y)>COST+1e-7
                residuals=[]
                for l,m in enumerate(masters):
                    data=(ordered,summed)[m.mode]
                    score=data[:,:,:-2]@T.as_tensor(m.x,device=dev)+data[:,:,-2 if l<2 else -1]
                    residuals.append(score if l<2 else score.masked_fill(~admitted[:,None],-1e4))
                return (c,R,Y),(ordered,summed),residuals
            def collect(z,tag):
                phys,data,rr=evaluate(z)
                idx=indices(n,dev)
                ids=[scalar(idx[1]).tolist(),idx[4]]
                for l,(m,score) in enumerate(zip(masters,rr)):
                    val,index=score.max(1)
                    counts[l]+=int((val>-9999).sum())
                    for b in val.argsort(descending=True)[:4].tolist():
                        value=float(val[b])
                        violations[l]=max(violations[l],value)
                        if value<=1e-6:continue
                        j=int(index[b]); name=f'r{rnd}n{n}{tag}b{b}'
                        casebook[name]=pack(*(scalar(v[b]) for v in phys))
                        m.add(scalar(data[m.mode][b,j:j+1]),[(name,*ids[m.mode][j])])
                return T.stack([x.max(1).values for x in rr])
            val=collect(z,'random')
            # Two-sided simultaneous-perturbation gradient ascent on each master's worst row.
            seed=val.argmax(1)
            best=z[seed].clone()
            current=val[T.arange(4,device=dev),seed]
            def objectives(v):
                score=evaluate(v)[2]
                return T.stack([sc[h].max() for h,sc in enumerate(score)])
            for step in range(3):
                direction=gauss(best.shape).sign()
                plus,minus=objectives(best+.005*direction),objectives(best-.005*direction)
                grad=((plus-minus)/.01).clamp(-5,5)
                prop=best+.04*grad[:,None,None,None]*direction
                v=objectives(prop)
                best=T.where((v>current)[:,None,None,None],prop,best)
                current=T.maximum(v,current)
            collect(best,'gradient')
        post={label(m):m.fit() for m in masters}
        history.append(dict(round=rnd+1,proposals=args.batch*len(SIZES),evaluated=counts,max_residual=violations,tau=post))
        save()
        print('float round',rnd+1,post,'max',violations,flush=True)
if __name__=='__main__':main()
