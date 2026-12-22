# (c) 2026 Vlad-Andrei Pomirleanu
"""Equal-case summaries and orthographic fields in vector primitives."""
import math,statistics as stat
import numpy as np
from .graphics import (Page,LEFT,RIGHT,INNER,ILLUSTRATIONS,blend,ramp,scale,text_width,
                       DENSE,MIX,FNO,VECTOR,ATTN,S16,S32,MAIN,WIDE,BF,DET,GLOBAL,RANDOM)
from .tables import Book,TEST,SCALE,SEEDS,csv_data
from seal import ROOT,CREDIT,ensure,write,require_test,sha
from evaluate import PREVIOUS,VARIANTS,FAMILIES,REGISTRY,VOLUMES,FIGURES,label
from schur.datasets import ORDERS
from schur import guards
import limits
CANDIDATES=PREVIOUS+(MAIN,WIDE,BF,DET)
LINES=(DENSE,MIX,VECTOR,ATTN,FNO,S16,MAIN,WIDE,BF,DET)
TITLES={S16:'SchurOp-v1-16',S32:'SchurOp-v1-32'}
def name(k):return TITLES.get(k,k)
def tick(x):
    if x>=1.e6:return f'{x/1e6:g}M'
    if x>=1.e3:return f'{x/1e3:g}k'
    if x<.0001:return f'{x:.0e}'
    return f'{x:g}'
def number(x,dec=3):
    if x is None:return '—'
    if abs(x)>=1000:return f'{x:.1e}'
    return f'{x:.{dec if abs(x)<10 else min(dec,2)}f}'
def stamp(p,x,y,k,width=135,size=11.6):
    p.mark(x+6,y-3.8,k,4.)
    p.text(x+19,y,name(k),size,p.ink,'Medium' if k in VARIANTS else 'Main',maxw=width-19)
def label_key(p,items,y):
    width=INNER/len(items)
    for i,k in enumerate(items):
        stamp(p,LEFT+width*i,y,k,width-10.,10.4)
def logchart(p,x,y,w,h,series,xticks,logx=True,barrier=False,heap=False):
    # Cell bounds include the axis labels.
    x0=x+42;x1=x+w-16;y0=y+10;y1=y+h-24
    data=[(a,b) for pts in series.values() for a,b in pts if b is not None]
    low=min(b for a,b in data)*.83
    high=max(b for a,b in data)*1.21
    if heap:high=max(high,10500.)
    sx=scale(min(a for a,b in data),max(a for a,b in data),x0,x1,logx)
    sy=scale(low,high,y1,y0,True)
    ensure(low>0.,'Log domain')
    if barrier:
        u=sx(4392)
        p.rect(x0,y0,u-x0,y1-y0,blend(p.bg,p.color[DENSE],.07))
        p.line(u,y0,u,y1,p.color[DENSE],.9,[2,3])
    ticks=[k*10.**i for i in range(math.floor(math.log10(low)),int(math.ceil(math.log10(high)))+1)
           for k in (1,2,5) if low<=k*10.**i<=high]
    if len(ticks)>9:ticks=[q for q in ticks if math.isclose(math.log10(q),round(math.log10(q)),abs_tol=1e-10)]
    for q in ticks:
        yy=sy(q)
        p.line(x0,yy,x1,yy,p.rule,.62)
        p.text(x0-8,yy+3.4,tick(q),10,p.mute,'Main','r',maxw=33)
    if heap:
        yy=sy(8000.)
        p.line(x0,yy,x1,yy,p.color[DENSE],1.,[4,3])
    p.line(x0,y1,x1,y1,p.rule,.8)
    for v,l in xticks:
        a=sx(v)
        p.line(a,y1,a,y1+4,p.mute,.65)
        p.text(a,y1+17,l,10.2,p.mute,'Main','c')
    for k,line in series.items():
        path=[(sx(a),sy(b)) for a,b in line if b is not None]
        c=p.color[k]
        dash={S16:[4,3],S32:[2,3],BF:[5,2],DET:[2.5,2],MIX:[6,3],FNO:[1,3]}.get(k)
        p.curve(path,c,2.1 if k in (MAIN,WIDE) else 1.4,dash)
        for i,(u,v) in enumerate(path):
            if logx or i in (0,4,8,12,16):p.mark(u,v,k,2.55 if logx else 2.85)
def strength(p,x,y,w,value,values,dec=3):
    if value is None:
        p.text(x+w/2,y,'—',11,p.mute,'Main','c');return
    a,b=min(values),max(values)
    f=(b-value)/max(b-a,1.e-12)
    c=blend(p.bg,p.blue,.045+.205*f)
    p.rect(x,y-13,w,18.3,c)
    p.text(x+w*.5,y,number(value,dec),11.35,p.ink,'Strong' if value==a else 'Main','c',maxw=w-8)
def plate1(data,dark,folder):
    p=Page(1,dark,'Validation and field accuracy',
       'Each model uses 4,000 matched updates. The first minimum on six validation crops selects the checkpoint for each seed.',folder)
    p.heading(LEFT,154,'A','Validation loss over training',625,'Mean of three seeds   /   log scale')
    ranked=sorted(CANDIDATES,key=data.val)
    logchart(p,LEFT,168,621,268,{k:list(zip(range(0,4001,250),data.trace(k))) for k in CANDIDATES},
             [(i,f'{i:,}') for i in range(0,4001,500)],False)
    p.heading(718,154,'B','Selected validation loss',482,'Lower is better')
    best=max(data.val(k) for k in ranked)
    for i,k in enumerate(ranked):
        y=182+i*24.1;val=data.val(k)
        stamp(p,718,y,k,164)
        p.rect(890,y-8.5,230,6.6,p.subtle)
        p.rect(890,y-8.5,230*val/best,6.6,p.color[k])
        p.text(RIGHT,y,number(val,5),11.6,p.ink,'Strong' if not i else 'Main','r',maxw=72)
    p.line(LEFT,449,RIGHT,449,p.rule)
    p.heading(LEFT,476,'C','Relative L2 error by system size',INNER,'Mean over structures and seeds   /   lower is better')
    ns=(512,2048,32768,142090,1048576)
    x0=242.;dx=(RIGHT-x0)/5
    p.text(LEFT,521,'Model',11.3,p.mute,'Medium')
    for i,n in enumerate(ns):
        x=x0+i*dx
        note=('7K00' if n==142090 else 'scan' if n==1048576 else '3 systems')
        p.text(x+dx/2,501,f'{n:,}   /   {note}',11.3,p.ink,'Medium','c')
        for j,s in enumerate(('Potential','Force')):
            p.text(x+(j+.5)*dx/2,521,s,10.3,p.mute,'Main','c')
    p.line(LEFT,529,RIGHT,529,p.rule)
    for i,k in enumerate(ranked):
        y=548+i*22.4
        stamp(p,LEFT,y,k,184,11.4)
        for j,n in enumerate(ns):
            for a,m in enumerate(('potential','force_relative')):
                values=[data.error(other,m,n) for other in ranked]
                strength(p,x0+dx*j+dx/2*a+2,y,dx/2-5,values[i],[v for v in values if v is not None])
    p.text(LEFT,816,'Stronger shading indicates lower errors within a column. Dashes mark the pair heap limit. Both v1 trunks use zero intersite hops after their initial gather.',
           11.6,p.mute,maxw=INNER)
    return p
def plate2(data,dark,folder):
    p=Page(2,dark,'What changes with the two-level operator?',
       'Dots give means across 16 held-out cases. Horizontal ranges span the three seed means. All rows use the same test structures.',folder)
    p.heading(LEFT,154,'A','Potential and force errors across the full test suite',INNER,'Each case has equal weight')
    order=(S16,S32,GLOBAL,RANDOM,MAIN,WIDE,BF,DET,VECTOR,ATTN,FNO)
    columns=[('potential','Potential   /   relative L2'),('force_relative','Force   /   relative L2'),('force_cosine','Force   /   cosine')]
    left=238.;cw=(RIGHT-left)/3
    for i,k in enumerate(order):
        y=219+i*24.8
        if k in (MAIN,WIDE):p.rect(LEFT-5,y-16,INNER+10,23.8,p.soft)
        stamp(p,LEFT,y,k,176)
    for j,(key,title) in enumerate(columns):
        values=[data.by_seed(k,key,TEST) for k in order]
        lo=min(map(min,values));hi=max(map(max,values));span=max(hi-lo,.001)
        x=left+j*cw
        sx=scale(lo-.05*span,hi+.05*span,x+7,x+cw-74)
        p.text(x+5,183,title,12.4,p.ink,'Medium')
        p.text(x+cw-10,183,'higher' if j==2 else 'lower',10.7,p.mute,'Main','r')
        for frac in [0.,.5,1.]:
            v=lo+frac*span;u=sx(v)
            p.line(u,207,u,479,p.rule,.65)
            p.text(u,200,number(v,2),9.9,p.mute,'Main','c')
        for i,k in enumerate(order):
            y=219+i*24.8;q=values[i];avg=stat.mean(q)
            p.line(sx(min(q)),y-4,sx(max(q)),y-4,p.color[k],2.35)
            p.dot(sx(avg),y-4,4.,p.color[k],p.bg,.7)
            p.text(x+cw-9,y,number(avg,4),11.4,p.ink,'Medium','r',maxw=61)
    p.line(LEFT,494,RIGHT,494,p.rule)
    p.heading(LEFT,521,'B','Matched change in relative error',544,'Positive means less error')
    pairs=((S16,MAIN),(S32,WIDE),(GLOBAL,MAIN),(RANDOM,MAIN),(MAIN,WIDE),(MAIN,BF),(MAIN,DET))
    short={S16:'v1-16',S32:'v1-32',MAIN:'v2-16',WIDE:'v2-32',BF:'BF16',DET:'Det16',GLOBAL:'Global',RANDOM:'Random'}
    changes=[[100.*(1.-stat.mean(data.by_seed(k,m,TEST))/stat.mean(data.by_seed(base,m,TEST)))
             for m in ('potential','force_relative')] for base,k in pairs]
    mag=max(max(map(abs,a)) for a in changes)
    p.text(LEFT,553,'Comparison',11.1,p.mute,'Medium')
    for j,title in enumerate(('Potential','Force')):
        x=265+j*178
        p.text(x+22,553,title,11.1,p.mute,'Medium','c')
        p.line(x,563,x,781,p.rule,.7)
    for i,(old,k) in enumerate(pairs):
        y=584+i*30.6
        p.text(LEFT,y,short[old]+'   to   '+short[k],12.2,p.ink,'Medium',maxw=139)
        for j,value in enumerate(changes[i]):
            x=265+j*178;v=value/max(mag,1.e-8)*57.
            col=p.blue if value>=0 else p.warm
            p.rect(min(x,x+v),y-10.5,abs(v),8.,col)
            p.text(x+121,y,f'{value:+.1f}%',11.1,col,'Medium','r',maxw=55)
    p.heading(632,521,'C','Error by system size',568,'7K00, 4V88 and aSi where available')
    keys=(S16,GLOBAL,RANDOM,MAIN,WIDE,VECTOR)
    ns=(512,2048,8192,32768,65536,142090)
    for j,(metric,title) in enumerate([('potential','Potential    /    relative L2'),('force_cosine','Force    /    cosine')]):
        x=632+j*295
        p.text(x,553,title,11.6,p.mute,'Medium')
        vals=np.array([[data.error(k,metric,n) for n in ns] for k in keys])
        margin=max(.01,.08*np.ptp(vals))
        sy=scale(vals.min()-margin,vals.max()+margin,754,574)
        sx=scale(512,142090,x+43,x+260,True)
        for q in np.linspace(vals.min(),vals.max(),4):
            p.line(x+43,sy(q),x+260,sy(q),p.rule,.6)
            p.text(x+35,sy(q)+3.5,number(q,2),9.9,p.mute,'Main','r',maxw=34)
        for n,s in ((512,'512'),(2048,'2k'),(8192,'8k'),(32768,'33k'),(142090,'142k')):
            p.text(sx(n),773,s,9.9,p.mute,'Main','c')
        for k,yy in zip(keys,vals):
            path=[(sx(n),sy(a)) for n,a in zip(ns,yy)]
            p.curve(path,p.color[k],1.9 if k in (MAIN,WIDE) else 1.25,[3,2] if k in (S16,GLOBAL,RANDOM) else None)
            for u,v in path:p.mark(u,v,k,2.8)
    p.text(LEFT,816,'The v1 comparisons change the entire trunk. Global removes leaf pivots. Random changes only the leaf order. The 32-slot model doubles both pivot counts.',
           11.6,p.mute,maxw=INNER)
    return p
def plate3(data,dark,folder):
    p=Page(3,dark,'Scaling to 1,048,576 sites',
      'The scaling series uses amorphous silicon through 262,144 sites and the 3D scan at the final point. Each point is the median of three synchronized calls.',folder)
    label_key(p,LINES,151)
    ticks=[(256,'256'),(1024,'1k'),(4096,'4k'),(16384,'16k'),(65536,'66k'),(262144,'262k'),(1048576,'1M')]
    for j,(k,title) in enumerate([('forward','Forward   /   ms'),('step','Supervised step   /   ms'),('active','Peak active device memory   /   MB')]):
        x=LEFT+j*389
        p.heading(x,190,'ABC'[j],title,371)
        logchart(p,x,205,371,275,{m:[(n,data.system(m,k,n)) for n in ORDERS] for m in LINES},
                 ticks,barrier=True,heap=k=='active')
        p.text(x+191,496,'Sites',10.6,p.mute,'Medium','c')
    p.line(LEFT,512,RIGHT,512,p.rule)
    p.heading(LEFT,540,'D','Million-site measurements',INNER,'Preparation is separate from the forward and update clocks')
    xpos=(318,451,588,727,886,1041,1194)
    for x,s in zip((LEFT,*xpos),('Model','Prep  /  s','Forward  /  s','Step  /  s','Forward ×','Step ×','Active  /  GB','Combined  /  GB')):
        p.text(x,569,s,11.3,p.mute,'Medium','l' if x==LEFT else 'r')
    p.line(LEFT,577,RIGHT,577,p.rule,.65)
    labels=(S16,MAIN,WIDE,BF,DET,VECTOR,ATTN,FNO)
    def val(m,k):return data.system(m,k,1048576)
    for i,k in enumerate(labels):
        y=597+i*24.4
        if k==MAIN:p.rect(LEFT-5,y-16,INNER+10,23,p.soft)
        stamp(p,LEFT,y,k,164)
        values=(val(k,'prep')/1000,val(k,'forward')/1000,val(k,'step')/1000,val(k,'forward')/val(MAIN,'forward'),
                val(k,'step')/val(MAIN,'step'),val(k,'active')/1000,val(k,'combined')/1000)
        for j,(x,v) in enumerate(zip(xpos,values)):
            p.text(x,y,number(v,2 if j in (3,4) else 3),12.,p.ink,'Medium' if k==MAIN else 'Main','r')
    p.text(LEFT,802,'Ratios use v2-16. The shaded region ends at the FP32 Dense-TriMul limit of 4,392 sites. The BF16 limit is 6,280 sites. The dashed horizontal line marks 8 GB.',11.4,p.mute,maxw=INNER)
    p.text(LEFT,821,'Active includes measured device allocations. Combined also charges the device cache and the process resident high-water mark. Both columns take the larger forward or step peak.',11.4,p.mute,maxw=INNER)
    return p
def camera(x):
    a=x.astype('d')-np.mean(x,axis=0,dtype='d')
    _,v=np.linalg.eigh(a.T@a)
    b=v[:,[2,1]]
    b*=np.sign(b[np.argmax(np.abs(b),axis=0),np.arange(2)])
    y=a@b
    return y-(np.max(y,axis=0)+np.min(y,axis=0))*.5
def clouds(coords,y,values):
    # The same projection and every site contribute to all four columns.
    proj=camera(coords)
    w=110;h=58
    a=proj*min((w-1.1)/np.ptp(proj[:,0]),(h-1.1)/np.ptp(proj[:,1]))
    a[:,1]*=-1
    z=np.rint(a+np.array([(w-1)*.5,(h-1)*.5])).astype('i')
    ids=z[:,0]+z[:,1]*w
    count=np.bincount(ids,minlength=w*h)
    idx=np.flatnonzero(count)
    def avg(v):return np.bincount(ids,weights=v,minlength=w*h)[idx]/count[idx]
    def fields(k):
        a=y if k is None else values[k]
        force=a[:,1:].astype('d')
        if k is not None:force-=y[:,1:]
        return avg(a[:,0]),avg(np.linalg.norm(force,axis=1))
    planes=[fields(k) for k in (None,*FIGURES)]
    limits=[float(np.quantile(np.abs(planes[0][j]),.98)) for j in (0,1)]
    return idx%w,idx//w,planes,limits
def field_map(p,x,y,bins,values,lim,colors,diverging):
    # Independent vector squares in occupied projection cells.
    pitch=2.23;w=110*pitch;h=58*pitch
    p.rect(x,y,w,h,blend(p.bg,p.rule,.14))
    q=values/max(lim,1.e-20)
    if diverging:q=.5+.5*q
    palette=[ramp(colors,t) for t in np.linspace(0,1,128)]
    for i,j,c in zip(*bins,np.clip(np.rint(q*127),0,127).astype('i')):
        p.rect(x+i*pitch,y+j*pitch,pitch+.10,pitch+.10,palette[c])
def legend(p,x,y,colors,lo,hi):
    for i in range(72):p.rect(x+i*1.22,y,1.3,6.6,ramp(colors,i/71))
    p.text(x,y+21,lo,9.5,p.mute,'Main')
    p.text(x+88,y+21,hi,9.5,p.mute,'Main','r')
def plate4(data,dark,folder):
    p=Page(4,dark,'Potential fields and force errors',
      'Each square averages all sites in one projected cell. The upper maps show potential. The lower maps compare force magnitude with the norm of the 3D force error.',folder)
    cool=('#5DA4FF','#253A55','#FFB36B') if dark else ('#1155B4','#F3F4F7','#CC4B12')
    hot=('#26234C','#7D61B0','#DB6170','#FFE089') if dark else ('#F1F1F9','#A6A9E5','#9343A1','#A5203A')
    pos=[166+i*262 for i in range(4)]
    for x,k in zip(pos,(None,*FIGURES)):
        s='Reference' if k is None else name(k)
        p.text(x+122.65,147,s,14.4,p.ink,'Medium','c')
    for row,(key,n) in enumerate(VOLUMES):
        y=161+row*316
        bx,by,planes,lim=clouds(*data.specimen(key,n))
        p.line(LEFT,y-3,RIGHT,y-3,p.rule,.65)
        p.text(LEFT,y+22,('7K00' if not row else '3D scan'),14.5,p.ink,'Strong')
        p.text(LEFT,y+40,f'{n:,} sites',11.4,p.mute,'Medium',maxw=107)
        p.text(LEFT,y+80,'Potential',11.6,p.ink,'Medium')
        legend(p,LEFT,y+92,cool,'−'+number(lim[0],2),number(lim[0],2))
        p.text(LEFT,y+189,'Force norm',11.6,p.ink,'Medium')
        p.text(LEFT,y+205,'or error norm',11.2,p.mute)
        legend(p,LEFT,y+218,hot,'0',number(lim[1],3))
        for x,(a,b) in zip(pos,planes):
            field_map(p,x,y+7,(bx,by),a,lim[0],cool,True)
            field_map(p,x,y+158,(bx,by),b,lim[1],hot,False)
        for i,x in enumerate(pos):
            p.text(x+122.65,y+151,'Reference magnitude' if not i else 'Error magnitude',10.8,p.mute,'Medium','c')
    p.text(LEFT,801,'The camera uses the first two principal axes of each structure. Color limits use the 98th percentile of the corresponding absolute reference cell means.',11.5,p.mute,maxw=INNER)
    p.text(LEFT,820,'All four columns use identical bins, orientations and color limits within a structure. Reference forces are shown at left. The other three lower maps use prediction minus reference.',11.5,p.mute,maxw=INNER)
    return p
PAGES=(plate1,plate2,plate3,plate4)
def render():
    lock=require_test()
    ensure((ROOT/'results/execution.json').is_file() and not (ROOT/'RELEASE.sha256').exists(),'Rendering phase')
    data=Book()
    limits.space(64000000)
    path=ROOT/'results/metrics.csv';raw=csv_data()
    if not path.exists():path.write_bytes(raw)
    ensure(path.read_bytes()==raw,'Tabular transcription')
    ledger=ROOT/'presentation/plates.json'
    if ledger.exists():
        from publication import figures
        return figures()
    reports=[]
    for page in PAGES:
        for dark in (False,True):
            reports.append(page(data,dark,ILLUSTRATIONS).save())
    write(ledger,dict(plates=reports,lock=lock,metrics=sha(path),guard=guards.receipt(),disk=limits.record()))
