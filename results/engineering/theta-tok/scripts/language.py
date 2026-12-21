# (c) 2026 Vlad-Andrei Pomirleanu
"""T2. Matched causal prediction of the next raw byte using prefix-only segmentation."""
import hashlib
import math
import time
from pathlib import Path
import numpy as np
from common import OUT, checksum, record, read, digest, budget
from datasets import texts
from byte_bench import restore
from subwords import NAMES, SHORT, COLS
from integers import examples, OPS, audit

BATCH=2048
SEC=90.
TRAIN_N=786432
HELD_N=32768
ARITH_TRAIN=12288
ARITH_TEST=256
SHIFT=b")99+q |"

def weights(seed):
    import torch
    torch.manual_seed(seed)
    torch.set_num_threads(4)
    nn=torch.nn
    return nn.Sequential(nn.Embedding(32768,24),nn.Flatten(),nn.Linear(COLS*24,384),
                         nn.SiLU(),nn.Dropout(.12),nn.Linear(384,256))

def stamp(net):
    h=hashlib.sha256()
    for p in net.parameters():
        h.update(p.detach().cpu().contiguous().numpy().tobytes())
    return h.hexdigest()

def select(doc,n,which,seed):
    if len(doc)<n:
        raise ValueError("Insufficient independent extent")
    key=70001 if which=="train" else 88003
    start=int(np.random.default_rng(seed+key).integers(len(doc)-n+1))
    return doc[start:start+n]

def training(model,seed,train,scale=TRAIN_N,problems=ARITH_TRAIN):
    import torch
    rng=np.random.default_rng(seed)
    xx=[]
    yy=[]
    def add(x,y):
        assert len(y)==len(x)
        xx.append(x)
        yy.append(np.frombuffer(y,"u1"))
    for name in ("code","prose","reference"):
        data=select(train[name][:-8192],scale,"train",seed)
        add(model.features(data)[:-1],data)
    a,b=[],[]
    seen=set()
    for _,_,_,q,y in examples(seed,problems,"train"):
        a.append(model.features(q+y)[len(q):-1])
        b.append(y)
        seen.add(q)
    if seen.intersection(q for _,_,_,q,_ in examples(seed,ARITH_TEST,"test")):
        raise ValueError("Arithmetic overlap")
    combined=np.concatenate(a)
    label=np.frombuffer(b"".join(b),"u1")
    order=rng.integers(len(label),size=scale)
    xx.append(combined[order]); yy.append(label[order])
    return torch.from_numpy(np.concatenate(xx).astype("i8")),torch.from_numpy(np.concatenate(yy).astype("i8"))

def validation(model,train):
    import torch
    xx=[]
    yy=[]
    for doc in train.values():
        raw=doc[-8192:]
        xx.append(model.features(raw)[:-1])
        yy.append(np.frombuffer(raw,"u1"))
    return torch.tensor(np.concatenate(xx),dtype=torch.long),torch.tensor(np.concatenate(yy),dtype=torch.long)

def optimize(net,x,y,seed,seconds,val=None):
    import torch
    optimizer=torch.optim.AdamW(net.parameters(),lr=.002,weight_decay=.01,foreach=True)
    generator=torch.Generator().manual_seed(seed+401)
    loss_fn=torch.nn.CrossEntropyLoss()
    clock=time.perf_counter
    n=0
    trace=[]
    best=float('inf')
    saved=None
    selected=None
    begin=clock()
    stamp_at=min(.5,seconds/2)
    while clock()-begin<seconds:
        i=torch.randint(len(y),(BATCH,),generator=generator)
        logits=net(x[i])
        loss=loss_fn(logits,y[i])
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        optimizer.step()
        n+=1
        elapsed=clock()-begin
        if elapsed>=stamp_at:
            row=dict(step=n,seconds=elapsed,bpb=float(loss.detach())/math.log(2.))
            if val is not None:
                net.eval()
                with torch.no_grad():
                    vx,vy=val
                    stat=sum(loss_fn(net(vx[i:i+BATCH]),vy[i:i+BATCH]).item()
                             for i in range(0,len(vx),BATCH))/(len(vx)//BATCH)
                    row["val_bpb"]=stat/math.log(2.)
                    if stat<best:
                        selected=n
                        best=stat
                        saved={k:p.clone() for k,p in net.state_dict().items()}
                net.train()
            trace.append(row)
            stamp_at+=5.
    if not torch.isfinite(loss):
        raise ArithmeticError("Nonfinite loss")
    elapsed=clock()-begin
    if saved is not None:
        net.load_state_dict(saved)
    return dict(seconds=elapsed,steps=n,batch=BATCH,examples=n*BATCH,trace=trace,selected=selected)

def mask(x,ablation):
    if ablation is None:
        return x
    x=x.copy()
    if ablation=="residues":
        numeric=(x[:,0]>=49)&(x[:,0]<=58)
        x[numeric,10:]=0
    elif ablation=="pieces":
        x[:,4:8]=0
    elif ablation=="local":
        x[:,:4]=0
        x[:,8:10]=0
    else:
        raise ValueError(ablation)
    return x

def code_score(net,model,raw,shift=0,ablation=None):
    import torch
    seq=SHIFT[:shift]+raw
    x=mask(model.features(seq)[shift:-1],ablation)
    y=torch.from_numpy(np.frombuffer(raw,"u1").astype("i8"))
    loss,correct=0.,0
    h=hashlib.sha256()
    with torch.inference_mode():
        for j in range(0,len(x),BATCH):
            labels=y[j:j+BATCH]
            logits=net(torch.from_numpy(x[j:j+BATCH].astype("i8")))
            loss+=torch.nn.functional.cross_entropy(logits.double(),labels,reduction="sum").item()
            correct+=int((logits.argmax(dim=-1)==labels).sum())
            h.update(logits.argmax(dim=-1).numpy().astype("u1").tobytes())
    return dict(n=len(raw),shift=shift,bpb=loss/len(raw)/math.log(2.),
                perplexity=math.exp(loss/len(raw)),accuracy=correct/len(raw),
                predicted_argmax= h.hexdigest())

def greedy(net,model,items,shift=0,ablation=None):
    import torch
    result={}
    with torch.inference_mode():
        for symbol in OPS:
            group=[(SHIFT[:shift]+q,y) for op,a,b,q,y in items if op==symbol]
            mat=np.stack([np.frombuffer(q,"u1") for q,_ in group])
            target=[y for _,y in group]
            answer=[bytearray() for _ in group]
            stopped=np.zeros(len(group),dtype=bool)
            for _ in range(max(map(len,target))):
                x=mask(model.final(mat),ablation)
                logits=net(torch.from_numpy(x.astype("i8")))
                new=logits.argmax(1).numpy().astype("u1")
                for i in np.flatnonzero(~stopped):
                    answer[i].append(int(new[i]))
                stopped|=new==10
                mat=np.column_stack((mat,new))
                if stopped.all():
                    break
            ok=sum(a==b for a,b in zip(answer,target))
            digit_hits=sum(sum(x==y for x,y in zip(a,b[:-1])) for a,b in zip(answer,target))
            digits=sum(len(t)-1 for t in target)
            result[symbol]=dict(correct=ok,cases=len(target),accuracy=ok/len(target),digit_hits=digit_hits,
                                digits=digits,digit_accuracy=digit_hits/digits,
                                answer_sha256=checksum(b"\x00".join(answer)))
    return result

def prefix_check(net,model,raw,seed):
    import torch
    rng=np.random.default_rng(seed)
    x=raw[:1024]
    base=model.features(x)
    different=0
    with torch.inference_mode():
        expected=net(torch.tensor(base,dtype=torch.long)).numpy()
        for k in (0,1,7,31,64,127,263,509,751,1022):
            alt=x[:k]+rng.bytes(len(x)-k)
            obs=model.features(alt)
            assert np.array_equal(obs[:k+1],base[:k+1])
            got=net(torch.tensor(obs,dtype=torch.long)).numpy()
            different+=int(np.bitwise_count(expected[:k+1].view("u4")^got[:k+1].view("u4")).sum())
    if different:
        raise ValueError("Future-byte sensitivity")
    return dict(probes=10,changed_bits=different)

def score(net,model,seed,test,arithmetic=ARITH_TEST,n=HELD_N,shift_set=range(8)):
    net.eval()
    held={k:select(v,n,"test",seed) for k,v in test.items()}
    text={k:[code_score(net,model,raw,i) for i in shift_set] for k,raw in held.items()}
    tasks=examples(seed,arithmetic,"test")
    learned=[greedy(net,model,tasks,i) for i in shift_set]
    strict={k:prefix_check(net,model,v,seed) for k,v in held.items()}
    ablations={}
    if model.kind==4:
        for label in ("residues","pieces","local"):
            ablations[label]=dict(text={k:code_score(net,model,v,0,label) for k,v in held.items()},
                                  arithmetic=greedy(net,model,tasks,0,label))
    return dict(text=text,arithmetic=learned,causality=strict,ablations=ablations,
                test_ids={k:checksum(v) for k,v in held.items()})

def run(kind,seed):
    from common import AUTHOR
    net=weights(seed)
    model=restore(kind,seed)
    t=time.perf_counter()
    train,test,_=texts()
    x,y=training(model,seed,train)
    val=validation(model,train)
    prep=time.perf_counter()-t
    initial=stamp(net)
    fit=optimize(net,x,y,seed,SEC,val)
    out=OUT/"t2"
    out.mkdir(exist_ok=True,parents=True)
    key=f"{SHORT[kind]}_{seed}"
    dst=out/(key+".npz")
    if dst.exists():
        raise FileExistsError(key)
    np.savez(dst,author=AUTHOR,**{n:p.detach().numpy() for n,p in net.named_parameters()})
    result=score(net,model,seed,test)
    item=dict(seed=seed,method=NAMES[kind],params=sum(p.numel() for p in net.parameters()),
              initial=initial,fitted=stamp(net),training=fit,prep_s=prep,weights=digest(dst),
              evaluation=result,memory=budget())
    if kind==4:
        item["arithmetic_control"]=audit(seed)
    record(out/(key+".json"),item)
    print(key,"steps",fit["steps"],"BPB",[round(g[0]["bpb"],3) for g in result["text"].values()],flush=True)

def rescore(kind,seed,full=False):
    import torch
    root=OUT/"t2"
    key=f"{SHORT[kind]}_{seed}"
    state=read(root/(key+".json"))
    path=root/(key+".npz")
    assert digest(path)==state["weights"]
    net=weights(seed)
    assert stamp(net)==state["initial"]
    with np.load(path,allow_pickle=False) as pack:
        net.load_state_dict({k:torch.from_numpy(pack[k]) for k,_ in net.named_parameters()})
    assert stamp(net)==state["fitted"]
    net.eval()
    model=restore(kind,seed)
    train,test,_=texts()
    if full:
        assert score(net,model,seed,test)==state["evaluation"]
    else:
        for name,doc in test.items():
            raw=select(doc,HELD_N,"test",seed)
            ref=state["evaluation"]["text"][name][0]
            obs=code_score(net,model,raw)
            assert obs["predicted_argmax"]==ref["predicted_argmax"] and abs(obs["bpb"]-ref["bpb"])<1.e-8
        arithmetic=greedy(net,model,examples(seed,ARITH_TEST,"test"))
        assert arithmetic==state["evaluation"]["arithmetic"][0]
    return state["fitted"]
