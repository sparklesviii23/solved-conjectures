# (c) 2026 Vlad-Andrei Pomirleanu
"""Independent, unsliced PyTorch CPU differentiation of the Det16 equations."""
import math
import numpy as np
import torch as t
from v2.weights import walsh
from v2.geometry import DET
from seal import ensure
def evaluate(graph,coeff,target):
    ensure(graph.name==DET,'Fixed grid CPU reference')
    t.set_num_threads(5)
    x=t.from_numpy(graph.xyz);g=t.from_numpy(graph.ug);l=t.from_numpy(graph.ul)
    r=t.from_numpy(graph.r).unsqueeze(2);u=t.from_numpy(graph.unit)
    neighbors=t.from_numpy(graph.near).long()
    mass=t.from_numpy(graph.mg);gram=t.from_numpy(graph.gg)
    inv=(r>0).float()/r.clamp_min(.06)
    yukawa=inv*t.exp(-r*t.tensor([0.,.04,.12,.35]))
    sine=inv*t.sin(t.clamp_max(r,12.)*t.tensor([j*math.pi/12 for j in range(1,9)]))
    filters=t.cat((yukawa,inv*yukawa,sine),2)
    w={k:t.tensor(np.asarray(a),dtype=t.float32,requires_grad=True) for k,a in coeff.items()}
    w0=t.from_numpy(walsh())
    h=t.from_numpy(graph.f)@w0@w['embed']
    v=t.zeros((len(x),3,8))
    square=(x*x).sum(1,keepdim=True)
    loc=t.cat([t.ones_like(square),x,square],1)
    def soft(a,c):return a*t.rsqrt(1.+a*a/(c*c))
    def soft3(a,c):return a*t.rsqrt(1.+(a*a).sum(1,keepdim=True)/(c*c))
    for j in range(4):
        z={k[2:]:p for k,p in w.items() if k.startswith(str(j)+'_')}
        src=h@z['source']
        polar=v@z['vsource'] if j else None
        a=src[:,:5,None]*loc[:,None,:]
        if j:a=t.cat([a,polar[:,:,:5].transpose(1,2)],-1)
        m=a.reshape(-1,64,5,a.shape[-1]).transpose(1,2)
        with t.no_grad():
            code=t.round((g.unsqueeze(4)*m.unsqueeze(3))*float(1<<30)).long()
            fixed=code.sum((0,2)).float()/float(1<<30)
        real=(g.transpose(2,3)@m).sum(0)
        global_m=fixed+(real-real.detach())
        c=z['gram']
        y=c[:,0,None,None]*global_m+c[:,1,None,None]*(gram@global_m)
        correction=c[:,2,None,None]*(gram@(gram@global_m[:,:,:1]))
        left=t.cat((y[:,:,:1]+correction,y[:,:,1:],mass),2)
        count=l.sum(2).unsqueeze(-1)
        right=t.cat((l.transpose(2,3)@m,t.sign(count)*t.log1p(count.abs())),3)
        atoms=g@left+l@right
        atoms=atoms.permute(0,2,3,1).reshape(len(x),-1,5)@z['scales']
        mono=atoms[:,0,:];dipole=atoms[:,1:4,:]
        quad=square*mono-2*(x.unsqueeze(-1)*dipole).sum(1)+atoms[:,4,:]
        field=x.unsqueeze(2)*mono.unsqueeze(1)-dipole
        terms=filters@z['filters']
        short=(src[:,13:21][neighbors]*terms[:,:,:8]).sum(1)
        dr=terms[:,:,8:16]*src[:,21:][neighbors]
        vec=(u.unsqueeze(-1)*dr.unsqueeze(2)).sum(1)*src[:,None,5:13]
        group=[.12*soft3(field,2.)]
        if j:
            vec=vec+(terms[:,:,None,16:]*polar[:,:,5:][neighbors]).sum(1)
            group=[v,*group,.16*soft3(atoms[:,5:8],2.)]
        vector=t.cat(group+[vec],dim=-1)
        a,b,inc=t.chunk(vector@z['vectors'],3,dim=2)
        invariants=t.cat([.24*soft(mono,8.),.2*soft(quad,6.),soft(short,4.)],dim=1)
        scalars=t.cat([h,invariants,.04*atoms[:,-1],t.sqrt(1.e-6+(a*a).sum(1)),(a*b).sum(1)],dim=1)
        feature=scalars*t.rsqrt((scalars*scalars).mean(1,keepdim=True)+1.e-5)*z['gain']+z['shift']
        hidden=t.nn.functional.silu(feature@z['expand'])
        y=sum(part@kern for part,kern in zip(hidden.chunk(4,1),z['reduce'].chunk(4,0)))
        weight=.5+.3*t.tanh(y[:,64:]+t.nn.functional.silu(h@z['gate1'])@z['gate2'])
        h=h+(.2*y[:,:64]+.35*(invariants@z['skip'])+z['bias'])
        v=v+inc*weight.unsqueeze(1)
    force=(v@w['force']).squeeze(-1)@t.from_numpy(graph.frame).T
    pred=t.cat((h@w['scalar']+w['offset'],force),1)
    d=pred[:len(graph)]-t.from_numpy(graph.target(target)[:len(graph)])
    objective=(d[:,0]**2).mean()+12.*(d[:,1:]**2).mean()
    objective.backward()
    return graph.restore(pred.detach().numpy()),{k:p.grad.numpy() for k,p in w.items()}
