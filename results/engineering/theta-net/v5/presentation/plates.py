# (c) 2026 Vlad-Andrei Pomirleanu
"""Equal-case summaries and orthographic fields in vector primitives."""
import math,statistics as stat
import numpy as np
from .graphics import (Page,LEFT,RIGHT,INNER,ILLUSTRATIONS,blend,ramp,scale,text_width,
                       DENSE,MIX,FNO,VECTOR,ATTN,S16,S32,MAIN,WIDE,BF,DET,OLD,PRIOR,DIRECT,TWO)
from .tables import Book,TEST,SCALE,SEEDS,csv_data,regions_csv
from seal import ROOT,CREDIT,ensure,write,require_test,sha
from evaluate import PREVIOUS,VARIANTS,FAMILIES,REGISTRY,VOLUMES,FIGURES,label
from schur.datasets import ORDERS
from schur import guards
import limits
CANDIDATES=(DENSE,VECTOR,ATTN,S32,PRIOR,MAIN,WIDE,BF,DET)
LINES=(DENSE,VECTOR,PRIOR,DIRECT,TWO,MAIN,WIDE,BF,DET)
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
        dash={S16:[4,3],S32:[2,3],BF:[5,2],DET:[2.5,2],PRIOR:[4,3],TWO:[6,2],DIRECT:[2,2],MIX:[6,3],FNO:[1,3]}.get(k)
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
    p=Page(1,dark,'Field accuracy across seven size regimes',
       'Each fit uses 4,000 matched updates. The first minimum of the six-crop validation loss selects one checkpoint per seed.',folder)
    p.heading(LEFT,154,'A','Validation loss over training',625,'Mean of three seeds   /   logarithmic loss axis')
    ranked=sorted(CANDIDATES,key=data.val)
    logchart(p,LEFT,167,621,245,{k:list(zip(range(0,4001,250),data.trace(k))) for k in CANDIDATES},
             [(i,f'{i:,}') for i in range(0,4001,500)],False)
    p.text(367,428,'AdamW updates',10.7,p.mute,'Medium','c')
    p.heading(718,154,'B','Selected validation loss',482,'Log scale   /   lower is better')
    lo=min(data.val(k) for k in ranked);hi=max(data.val(k) for k in ranked)
    xmap=scale(lo*.8,hi*1.25,884,1116,True)
    for i,k in enumerate(ranked):
        y=184+i*28.3;val=data.val(k)
        stamp(p,718,y,k,157)
        p.line(884,y-4,1116,y-4,p.rule,1.)
        p.line(884,y-4,xmap(val),y-4,p.color[k],2.)
        p.mark(xmap(val),y-4,k,4.)
        p.text(RIGHT,y,f'{val:.6f}',11.6,p.ink,'Strong' if not i else 'Main','r',maxw=72)
    p.line(LEFT,448,RIGHT,448,p.rule)
    p.heading(LEFT,476,'C','Relative L2 error by system size',INNER,'Means over seeds and systems   /   lower is better')
    ns=(512,2048,8192,32768,65536,142090,1048576)
    x0=214.;dx=(RIGHT-x0)/len(ns)
    p.text(LEFT,522,'Model',11.3,p.mute,'Medium')
    for i,n in enumerate(ns):
        x=x0+i*dx
        note=('7K00' if n==142090 else 'scan' if n==1048576 else '3 systems')
        p.text(x+dx/2,501,f'{n:,}   /   {note}',11.3,p.ink,'Medium','c',maxw=dx-7)
        for j,t in enumerate(('Potential','Force')):
            p.text(x+(j+.5)*dx/2,522,t,10.3,p.mute,'Main','c')
    p.line(LEFT,530,RIGHT,530,p.rule)
    for i,k in enumerate(ranked):
        y=552+i*27.4
        stamp(p,LEFT,y,k,161,11.8)
        for j,n in enumerate(ns):
            for a,m in enumerate(('potential','force_relative')):
                values=[data.error(other,m,n) for other in ranked]
                strength(p,x0+dx*j+dx/2*a+2,y,dx/2-5,values[i],[v for v in values if v is not None],4)
    p.text(LEFT,803,'Stronger shading indicates lower error in each column. Bold entries have the lowest unrounded means. A dash marks an excluded dense calculation.',11.4,p.mute,maxw=INNER)
    p.text(LEFT,822,'The first five sizes pool 7K00, 4V88 and amorphous silicon. The scan is a scaling measurement and is excluded from the 16-case test mean.',11.4,p.mute,maxw=INNER)
    return p

def plate2(data,dark,folder):
    p=Page(2,dark,'Force conservation and size extrapolation',
       'Three displacements probe the energy slope after geometry and screening are rebuilt. Each operator uses the same charges and the same directions.',folder)
    p.heading(LEFT,154,'A','Energy–force residual',418,'16 test cases   /   lower is better')
    models=(VECTOR,OLD,PRIOR,DIRECT,TWO,MAIN,WIDE,BF,DET)
    stats={m:data.by_seed(m,'conservation',TEST) for m in models}
    sx=scale(0.,1.,219,392)
    for v in (0.,.25,.5,.75,1.):
        x=sx(v)
        p.line(x,176,x,409,p.rule,.55)
        p.text(x,425,f'{v:g}',10.,p.mute,'Main','c')
    for i,k in enumerate(models):
        y=193+i*25.6
        stamp(p,LEFT,y,k,164,11.3)
        v=stat.mean(stats[k])
        p.line(sx(0.),y-4,sx(v),y-4,p.color[k],2.)
        p.mark(sx(v),y-4,k,3.8)
        p.text(462,y,number(v,4),11.7,p.ink,'Medium','r')
    chart=(PRIOR,TWO,MAIN,WIDE)
    for i,m in enumerate(chart):stamp(p,514+173*i,153,m,171,11.3)
    orders=[n for n in ORDERS if 512<=n<=262144]
    for j,(k,title) in enumerate([('potential','Potential   /   relative L2'),('force_relative','Force   /   relative L2')]):
        x=512+j*353
        p.heading(x,191,'BC'[j],title,334)
        def curve(m):return [(n,stat.mean(data.by_seed(m,k,[('aSi',n)]))) for n in orders]
        logchart(p,x,205,335,220,{m:curve(m) for m in chart},
                 [(512,'512'),(2048,'2k'),(8192,'8k'),(32768,'33k'),(131072,'131k'),(262144,'262k')])
    p.text(855,439,'Amorphous silicon sites   /   logarithmic axes',10.7,p.mute,'Medium','c')
    p.line(LEFT,458,RIGHT,458,p.rule)
    p.heading(LEFT,485,'D','Short-distance error on the 3D scan',620,'Seed 13   /   relative L2')
    rows=(VECTOR,PRIOR,DIRECT,TWO,MAIN,WIDE,BF,DET)
    reg={k:data.region(k,'scan',1048576) for k in rows}
    keys=('below','above_or_equal')
    p.text(LEFT,535,'Model',11.4,p.mute,'Medium')
    for j,m in enumerate(keys):
        center=332+219*j
        count=reg[MAIN][m]['count']
        p.text(center,513,('< 0.4 Å' if j==0 else '≥ 0.4 Å')+f'    /    {count:,} sites',11.7,p.ink,'Medium','c')
        for h,title in enumerate(('Potential','Force')):
            p.text(center-51+102*h,535,title,10.6,p.mute,'Medium','c')
    p.line(LEFT,544,665,544,p.rule,.65)
    for i,k in enumerate(rows):
        y=566+27.1*i
        stamp(p,LEFT,y,k,169,11.5)
        for j,m in enumerate(keys):
            for h,metric in enumerate(('potential','force_relative')):
                values=[reg[n][m][metric] for n in rows]
                strength(p,332+219*j-51+102*h-47,y,94,values[i],values,4)
    p.heading(712,485,'E','Large-system controls',488,'Seven tests at 32,768 sites or more')
    p.text(712,519,'Model',11.3,p.mute,'Medium')
    for x,s in [(1007,'Potential'),(1101,'Force'),(1196,'Residual')]:
        p.text(x,519,s,11.3,p.mute,'Medium','r')
    p.line(712,528,RIGHT,528,p.rule,.65)
    for i,k in enumerate((PRIOR,DIRECT,TWO,MAIN,WIDE)):
        y=552+27.1*i
        if k==MAIN:p.rect(707,y-17,496,24,p.soft)
        stamp(p,712,y,k,188,11.6)
        for h,metric in enumerate(('potential','force_relative','conservation')):
            v=stat.mean(data.by_seed(k,metric,[q for q in TEST if q[1]>=32768]))
            p.text(1007+h*94,y,number(v,4),11.8,p.ink,'Medium' if k==MAIN else 'Main','r')
    p.line(712,680,RIGHT,680,p.rule,.65)
    p.text(712,705,'DirectForce reads a polar vector from the shared representation.',11.4,p.ink,maxw=484)
    p.text(712,724,'TwoLevelNoMeso replaces the six meso slots with global pivots.',11.4,p.ink,maxw=484)
    p.text(712,743,'The 32-slot model doubles the pivot count at each level.',11.4,p.ink,maxw=484)
    p.text(712,762,'The two error columns use the relative L2 norm.',11.4,p.ink,maxw=484)
    p.text(LEFT,803,'Each scan group uses the nearest other site in three dimensions. Both the error norm and its reference norm are evaluated within that group.',11.4,p.mute,maxw=INNER)
    p.text(LEFT,822,'The displacement amplitude is 1/128 Å. The residual divides the norm of the slope mismatch by the sum of the two slope norms. Panels A–C and E average three seeds.',11.4,p.mute,maxw=INNER)
    return p

def plate3(data,dark,folder):
    p=Page(3,dark,'Forward and training costs at one million sites',
      'The scaling series uses amorphous silicon through 262,144 sites and the 3D scan at the final point. Each point is the median of three synchronized calls.',folder)
    label_key(p,LINES,151)
    ticks=[(256,'256'),(2048,'2k'),(16384,'16k'),(131072,'131k'),(1048576,'1M')]
    for j,(k,title) in enumerate([('forward','Forward   /   ms'),('step','Supervised step   /   ms'),
                                   ('active','Active Metal   /   MB'),('combined','Combined peak   /   MB')]):
        x=LEFT+j*292
        p.heading(x,190,'ABCD'[j],title,275)
        logchart(p,x,205,273,268,{m:[(n,data.system(m,k,n)) for n in ORDERS] for m in LINES},
                 ticks,barrier=True,heap=k=='combined')
        p.text(x+148,491,'Sites',10.6,p.mute,'Medium','c')
    p.line(LEFT,508,RIGHT,508,p.rule)
    p.heading(LEFT,536,'E','Measured costs on the 1,048,576-site scan',INNER,'Preparation is separate   /   ratios use the direct force head')
    xpos=(318,451,588,727,886,1041,1194)
    for x,s in zip((LEFT,*xpos),('Model','Prep  /  s','Forward  /  s','Step  /  s','Forward ×','Step ×','Active  /  GB','Combined  /  GB')):
        p.text(x,564,s,11.3,p.mute,'Medium','l' if x==LEFT else 'r')
    p.line(LEFT,573,RIGHT,573,p.rule,.65)
    labels=(VECTOR,PRIOR,DIRECT,TWO,MAIN,WIDE,BF,DET)
    def val(m,k):return data.system(m,k,1048576)
    for i,k in enumerate(labels):
        y=594+i*24.8
        if k==MAIN:p.rect(LEFT-5,y-16,INNER+10,23,p.soft)
        stamp(p,LEFT,y,k,180)
        values=(val(k,'prep')/1000,val(k,'forward')/1000,val(k,'step')/1000,val(k,'forward')/val(DIRECT,'forward'),
                val(k,'step')/val(DIRECT,'step'),val(k,'active')/1000,val(k,'combined')/1000)
        for j,(x,v) in enumerate(zip(xpos,values)):
            p.text(x,y,number(v,2 if j in (3,4) else 3),12.,p.ink,'Medium' if k==MAIN else 'Main','r')
    p.text(LEFT,803,'Each chart has logarithmic axes. The shaded region ends at the FP32 Dense-TriMul forward limit of 4,392 sites. The horizontal dashed line marks 8 GB.',11.4,p.mute,maxw=INNER)
    p.text(LEFT,822,'Combined memory includes the device cache and the process resident high-water mark. Both memory columns take the larger forward or supervised step peak.',11.4,p.mute,maxw=INNER)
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
    planes=[fields(k) for k in (None,VECTOR,PRIOR,WIDE)]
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
    for x,k in zip(pos,(None,VECTOR,PRIOR,WIDE)):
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
            if not i:caption='Reference force magnitude'
            else:
                model=(VECTOR,PRIOR,WIDE)[i-1]
                err=data.cases[model,key,n][0]['scores']['force_relative']
                caption='3D error    /    relative L2  '+number(err,4)
            p.text(x+122.65,y+151,caption,10.8,p.mute,'Medium','c')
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
    regional=ROOT/'results/regions.csv';text=regions_csv()
    if not regional.exists():regional.write_bytes(text)
    ensure(regional.read_bytes()==text,'Regional transcription')
    ledger=ROOT/'presentation/plates.json'
    if ledger.exists():
        from publication import figures
        return figures()
    reports=[]
    for page in PAGES:
        for dark in (False,True):
            reports.append(page(data,dark,ILLUSTRATIONS).save())
    write(ledger,dict(plates=reports,lock=lock,metrics=sha(path),regions=sha(regional),guard=guards.receipt(),disk=limits.record()))
