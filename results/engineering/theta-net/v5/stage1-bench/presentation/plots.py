# (c) 2026 Vlad-Andrei Pomirleanu
"""Figure panels for the registered arithmetic means and spatial residuals."""
from graphics import *
from schur.datasets import heldout,ORDERS
from evaluate import mapfile
from fitting import SEEDS
from systems import path_for

def subset(data,task,name,n,source=None):
    return [r for r in data['scores'] if r['task']==task and r['name']==name and (r['n']==n or n is None)
            and (source is None or r['source']==source)]
def avg(data,task,name,n,k,source=None):
    a=subset(data,task,name,n,source)
    if not a:return None
    if k in ('step_active','active'):return max(r[k] for r in a)
    return mean([r[k] if k in r else r['scores'][k] for r in a])
def hundred(v):return None if v is None else v*100
def systems_point(data,name,n,dt='fp32'):
    return next((r for r in data['systems'] if r['name']==name and r['n']==n and r['dtype']==dt
                 and r['status']=='measured' and not r['endpoint']),None)
def linear_range(values,goal=4,pad=.12):
    a,b=min(values),max(values)
    d=b-a
    if d<1.e-12:d=max(abs(a)*.1,.01)
    raw=d/goal
    m=10**math.floor(math.log10(raw))
    inc=min([1,1.5,2,2.5,3,4,5,7.5,10],key=lambda t:abs(math.log(t*m/raw)))*m
    lo=math.floor((a-pad*d)/inc)*inc;hi=math.ceil((b+pad*d)/inc)*inc
    if a>=0 and lo<0:lo=0
    return lo,hi,list(np.linspace(lo,hi,round((hi-lo)/inc)+1))
def simple_ticks(values,maxplaces=5):
    for decimals in range(maxplaces+1):
        v=[f'{t:,.{decimals}f}' for t in values]
        if len(set(v))==len(v) and all(abs(float(z.replace(',',''))-k)<1.e-7 for z,k in zip(v,values)):return v
    return [f'{t:.3g}' for t in values]
def axis_log(nums,desired=4):
    a,b=math.log10(min(nums)),math.log10(max(nums))
    dr=max(b-a,.35)
    a-=.13*dr;b+=.13*dr
    def ticks(multipliers):
        return [s*10**k for k in range(math.floor(a),math.ceil(b)) for s in multipliers if a+.025<math.log10(s)+k<b-.025]
    options=[[1],[1,3],[1,2,5],[1,2,4,6],[1,1.5,2,3,5,7],[1,1.25,1.5,2,2.5,3,4,5,6,8]]
    draft=min([ticks(t) for t in options],key=lambda u:abs(len(u)-desired))
    if len(draft)>desired+1:draft=draft[::2]
    return (10**a,10**b,draft)
def axes(p,rect,xspan,yspan,xlabels=None,ylabels=None,xlog=False,ylog=False,grids=True):
    x,y,w,h=rect
    xa,xb,xt=xspan;ya,yb,yt=yspan
    xm=scale(xa,xb,x,x+w,xlog);ym=scale(ya,yb,y+h,y,ylog)
    if xlabels is None:xlabels=simple_ticks(xt)
    if ylabels is None:ylabels=simple_ticks(yt)
    for pos,label in zip(yt,ylabels):
        level=ym(pos);p.line(x,level,x+w,level,p.rule,.65)
        p.text(x-9,level+3.4,label,10.3,p.mute,'Main','r')
    for pos,label in zip(xt,xlabels):
        loc=xm(pos)
        if grids:p.line(loc,y,loc,y+h,p.rule,.55,[1.5,3.8])
        p.line(loc,y+h,loc,y+h+3.5,p.mute,.65)
        p.text(loc,y+h+18,label,10.2,p.mute,'Main','c')
    p.line(x,y+h,x+w,y+h,p.mute,.7)
    return xm,ym
def frontier(values,low):
    z=sorted(values,key=lambda d:(d[0],d[1] if low else -d[1]))
    keep=[];top=math.inf
    for a,b,*rest in z:
        score=b if low else -b
        if score<top:
            keep.append((a,b));top=score
    return keep
def trade(p,data,x,y,w,h,task,n,field,letter):
    mass=field=='step_active'
    key='auprc' if task=='N1' else 'potential'
    low=task=='N2'
    cost='Active update memory (MB)' if mass else 'Prepared update (ms)'
    values=[]
    for name in DISPLAY:
        work=avg(data,task,name,n,field)
        values.append((work*(1.e-6 if mass else 1.),100*avg(data,task,name,n,key),name))
    p.heading(x,y,letter,cost,w)
    p.text(x,y+21,'Relative potential error (%)   ·   lower is better' if low else
           'Contact AUPRC (%)   ·   higher is better',11.1,p.mute,maxw=w)
    xr=axis_log([t[0] for t in values],4)
    yr=linear_range([t[1] for t in values],4,.13)
    frame=(x+42,y+41,w-56,h-64)
    xx,yy=axes(p,frame,xr,yr,xlog=True)
    pts=[(xx(u),yy(v)) for u,v in frontier(values,low)]
    if pts:
        line=[(pts[0][0],y+41 if low else y+h-23)]
        for a,b in pts:
            if len(line)>1:line.append((a,line[-1][1]))
            line.append((a,b))
        line.append((x+w-14,pts[-1][1]))
        p.curve(line,p.mute,1.25,[3.,3.])
    marks=[(xx(u),yy(v),name) for u,v,name in values]
    for u,v,name in marks:p.mark(u,v,name,5.)
    rects=[(a-6,b-6,a+6,b+6) for a,b,_ in marks]
    opts=[(8.,3.,'l'),(-8.,3.,'r'),(0.,-9.,'c'),(0.,17.,'c')]
    for u,v,name in marks:
        if name in (S16,DENSE):
            p.label(u,v,'16' if name==S16 else 'Dense',opts,rects,(x+42,y+34,x+w-5,y+h-25),10.3,p.color[name])
def figure1(data,dark):
    p=Page(1,dark,'Prediction quality at equal update counts',
           'Seven main models share the same inputs and minibatches. Each point averages the selected states across seeds and structures.')
    p.key(149)
    p.line(LEFT,167,RIGHT,167,p.rule,.8)
    for x,label in ((LEFT,'N1     /     512 polymer sites'),(634,'N2     /     2,048 atoms')):
        p.text(x,194,label,12.6,p.blue,'Strong')
        p.line(x,204,x+566,204,p.rule,.8)
    for i,(task,n,field) in enumerate((('N1',512,'step_ms'),('N1',512,'step_active'),
                                      ('N2',2048,'step_ms'),('N2',2048,'step_active'))):
        x=[48,341,634,927][i]
        trade(p,data,x,232,273,245,task,n,field,'ABCD'[i])
    p.line(624,178,624,477,p.rule,.9)
    p.text(LEFT,504,'Dashed steps trace the measured Pareto frontier. Both cost axes use logarithmic scales. Memory is the largest active allocation across the selected cases.',
           11.6,p.mute,maxw=INNER)
    p.line(LEFT,524,RIGHT,524,p.rule,.8)
    p.heading(LEFT,553,'E','Accuracy as the input grows',INNER,'Bold entries mark the best mean among measured models')
    cells=[('N1',n,'auprc') for n in (128,512,2048)]+[('N2',n,'potential') for n in (512,2048,8192,32768,65536)]
    columns=[285,395,505,664,792,918,1044,1171]
    p.text(228,585,'N1    Contact AUPRC, %',12.1,p.blue,'Strong')
    p.text(600,585,'N2    Relative potential error, %',12.1,p.blue,'Strong')
    p.line(228,594,549,594,p.rule);p.line(600,594,RIGHT,594,p.rule)
    p.text(LEFT,615,'Model',11.2,p.mute,'Medium')
    for x,(_,n,_) in zip(columns,cells):p.text(x,615,num(n,0),11.2,p.mute,'Medium','r')
    p.line(LEFT,623,RIGHT,623,p.rule,.9)
    for row,name in enumerate(DISPLAY):
        y=643+25*row
        if row%2==1:p.rect(LEFT,y-16,INNER,24,p.soft if name==S16 else blend(p.bg,p.rule,.16))
        p.mark(LEFT+8,y-4,name,4.2);p.text(LEFT+24,y,name,12.3,p.ink,'Medium')
        for x,(task,n,k) in zip(columns,cells):
            value=hundred(avg(data,task,name,n,k))
            group=[hundred(avg(data,task,other,n,k)) for other in DISPLAY]
            target=(max if k=='auprc' else min)(v for v in group if v is not None)
            p.text(x,y,num(value,3 if k=='auprc' else 2),12.4,p.blue if value==target else p.mute if value is None else p.ink,
                   'Strong' if value==target else 'Main','r')
    p.line(572,574,572,798,p.rule,.9)
    p.text(LEFT,824,'A dash denotes a dense case beyond the registered heap budget. Each structure has equal weight. The auxiliary sequence groups failed the identity screen.',
           11.3,p.mute,maxw=INNER)
    return p.save()

FIELD_MODELS=(S16,FNO,VECTOR,ATTN)
FIELD_TESTS=(('7K00',142090,'Ribosome'),('aSi',65536,'Silicon'))
def frame3():
    depth=np.array([.54,-.74,.40]);depth/=np.linalg.norm(depth)
    u=np.cross(depth,[0.,0.,1.]);u/=np.linalg.norm(u)
    v=np.cross(depth,u)
    return np.stack((u,v),axis=1)
def quantize_hex(xy,pitch):
    # Axial coordinates, rounded in the three zero-sum components.
    u=xy[:,0]/pitch-xy[:,1]/(pitch*math.sqrt(3))
    v=2.*xy[:,1]/(pitch*math.sqrt(3))
    t=np.column_stack((u,v,-u-v))
    z=np.rint(t).astype(int);idx=np.argmax(np.abs(t-z),axis=1)
    z[np.arange(len(z)),idx]-=z.sum(1)
    ids,inv=np.unique(z[:,:2],axis=0,return_inverse=True)
    loc=np.column_stack((ids[:,0]+.5*ids[:,1],ids[:,1]*math.sqrt(3.)/2))*pitch
    return loc,inv.ravel()
def projection(x):
    xy=(x.astype('d')-x.mean(0))@frame3()
    xy-=.5*(xy.min(0)+xy.max(0))
    return xy*min(199/np.ptp(xy[:,0]),120/np.ptp(xy[:,1]))
def cluster(a,inv):
    return np.bincount(inv,weights=a)/np.bincount(inv)
def field_samples(e,values):
    xy=projection(e.obs.x);loc,inv=quantize_hex(xy,2.4)
    origin,group=quantize_hex(xy,23.)
    tail=np.column_stack([cluster(c,group) for c in xy.T])
    items=[{},{}]
    for name in FIELD_MODELS:
        error=values[name].astype('d')-e.ref.astype('d')
        a=np.abs(error[:,0]);b=np.linalg.norm(error[:,1:],axis=1)
        force=error[:,1:]@frame3()
        delta=np.column_stack([cluster(c,group) for c in force.T])
        keep=np.bincount(group)>max(1.,.2*len(xy)/len(tail))
        for index,u in enumerate([a,b]):
            items[index][name]=dict(value=cluster(u,inv),mae=float(np.mean(u)),loc=loc,
                    direction=delta[keep],position=tail[keep])
    for by_model in items:
        top=np.quantile(np.concatenate([t['value'] for t in by_model.values()]),.985)
        for t in by_model.values():t['high']=top
    return items

def draw_hex(p,x,y,entry,palette):
    lookup=[ramp(palette,q/95.) for q in range(96)]
    angles=np.arange(6)*math.pi/3.+math.pi/6.
    offsets=1.462*np.column_stack((np.cos(angles),np.sin(angles)))
    for point,v in zip(entry['loc'],entry['value']):
        i=max(0,min(95,round(v/entry['high']*95)))
        pts=offsets+(point+[x,y])
        p.polygon(pts,lookup[i])
def arrow(p,x,y,u,v,col):
    p.line(x,y,x+u,y+v,col,.85)
    p.curve([(x+.68*u-.20*v,y+.68*v+.20*u),(x+u,y+v),(x+.68*u+.20*v,y+.68*v-.20*u)],col,.9)
def force_arrows(p,x,y,t):
    vec=t['direction'];length=np.linalg.norm(vec,axis=1)
    for (a,b),d,r in zip(t['position'],vec,length):
        if r<=0:continue
        u,v=d/r*7.5
        a+=x;b+=y
        p.dot(a,b,5.55,'#263141')
        arrow(p,a-.5*u,b-.5*v,u,v,'#FFFFFF')
def magnitude(x):
    return f'{x:.{max(2,2-math.floor(math.log10(max(1.e-9,x))))}f}'
def figure2(data,dark):
    p=Page(2,dark,'Spatial errors in potential and force',
           'All sites enter the maps. Each hexagon averages absolute potential error or the length of the three-component force error along an oblique view.')
    pal=('#172A49','#155586','#168D96','#79BE8F','#F4D268','#FC7845','#C82A42')
    if dark:pal=('#223D67','#246394','#26A1AD','#9DD293','#FFDD75','#FF8753','#FC4D62')
    centers=[416,641,866,1091]
    for x,name in zip(centers,FIELD_MODELS):
        w=text_width(name,14,'Strong')
        p.mark(x-w/2-9,154,name,4.7);p.text(x+7,159,name,14,p.ink,'Strong','c')
    p.text(LEFT,158,'Configuration and quantity',12.3,p.mute,'Medium')
    p.line(LEFT,171,RIGHT,171,p.rule)
    for test,(key,n,title) in enumerate(FIELD_TESTS):
        e=heldout('N2',key,n)
        with np.load(mapfile(key,n),allow_pickle=False) as t:raw={name:t[name] for name in FIELD_MODELS}
        fields=field_samples(e,raw)
        for index,by_model in enumerate(fields):
            row=test*2+index;y=246+154*row
            maxval=by_model[S16]['high']
            p.text(LEFT,y-42,'ABCD'[row],15,p.blue,'Strong')
            p.text(LEFT+25,y-42,title+'   /   '+('Potential' if not index else 'Force'),15,p.ink,'Strong',maxw=218)
            p.text(LEFT+25,y-19,f'{key}   ·   {n:,} sites',11.7,p.mute,'Medium')
            p.text(LEFT+25,y+3,'Mean absolute error' if not index else 'Mean vector error norm',11.6,p.mute)
            for k in range(128):
                p.rect(LEFT+25+1.49*k,y+16,1.52,8,ramp(pal,k/127.))
            p.text(LEFT+25,y+40,'0',10,p.mute)
            p.text(LEFT+120,y+40,magnitude(maxval/2),10,p.mute,'Main','c')
            p.text(LEFT+216,y+40,'≥ '+magnitude(maxval),10,p.mute,'Medium','r')
            for x,name in zip(centers,FIELD_MODELS):
                item=by_model[name]
                draw_hex(p,x,y-6,item,pal)
                if index:force_arrows(p,x,y-6,item)
                p.text(x,y+69,magnitude(item['mae']),12.8,p.ink,'Medium','c')
            if row!=3:p.line(LEFT,y+78,RIGHT,y+78,p.rule,1 if row==1 else .6)
    p.line(302,177,302,786,p.rule,.7)
    for edge in (528.5,753.5,978.5):p.line(edge,177,edge,786,p.rule,.5)
    p.text(LEFT,809,'Each row shares a scale capped at its 98.5th percentile of occupied cells. The number under each map is the mean over individual sites in target units.',11.8,p.mute,maxw=INNER)
    p.text(LEFT,827,'Arrows show the direction of the mean projected force error in larger cells. Their lengths are fixed. Positions and directions use the same viewing plane.',11.8,p.mute,maxw=INNER)
    return p.save()

def across_seeds(task,name,n,k):
    from evaluate import location
    from schur.datasets import cases
    r=[read(location(task,key,order)) for key,order in cases(task) if order==n]
    return np.asarray([mean([t['scores'][k] for case in r for t in case['rows'] if t['name']==name and t['seed']==s]) for s in SEEDS])
def rank_lines(p,x,y,w,h,n,letter):
    p.heading(x,y,letter,f'Teacher error at {n:,} sites',w)
    p.text(x,y+21,'Relative error (%)',11.4,p.mute)
    ranks=(8,16,32);raw={}
    for rand in (0,1):
        for size in ranks:
            key=('Random-' if rand else 'SchurOp-')+str(size)
            raw[rand,size]=100*across_seeds('N3b',key,n,'relative')
    yspan=linear_range([z for pts in raw.values() for z in pts],5)
    frame=(x+47,y+44,w-62,h-96)
    xx,yy=axes(p,frame,(6,34,ranks),yspan)
    for rand,col in ((1,p.warm),(0,p.blue)):
        line=[(xx(k),yy(np.mean(raw[rand,k]))) for k in ranks]
        p.curve(line,col,2.1,[5.,3.] if rand else [])
        for i,k in enumerate(ranks):
            vals=raw[rand,k]
            u=xx(k)+(-4 if rand else 4)
            p.line(u,yy(min(vals)),u,yy(max(vals)),col,1.1)
            for lim in (min(vals),max(vals)):p.line(u-2.7,yy(lim),u+2.7,yy(lim),col,1.)
            cx,cy=line[i]
            if rand:
                p.polygon([(cx-4.9,cy),(cx,cy-4.9),(cx+4.9,cy),(cx,cy+4.9)],col,p.bg,.7)
            else:p.dot(cx,cy,3.8,col,p.bg,.8)
    p.text(x+w/2+13,y+h-10,'Slot budget',11.5,p.mute,'Medium','c')
def displacement_table(p,data):
    p.heading(LEFT,522,'D','Equilibrium displacement by test set',INNER,
              'Direct vector RMSD in Å    /    smaller is better')
    groups=[('R2',None),*[('aSi',n) for n in (512,2048,8192,32768,65536)]]
    mids=[307,489,640,791,942,1093]
    p.text(LEFT,560,'Model',11.4,p.mute,'Medium')
    for (name,n),cx in zip(groups,mids):
        p.text(cx,559,'QM9, all molecules' if n is None else f'{n:,} Si sites',11.3,p.mute,'Medium','c')
    p.line(LEFT,569,RIGHT,569,p.rule,.8)
    for k,name in enumerate((*DISPLAY,None)):
        y=591+27*k
        if name is None:
            p.line(LEFT,y-18,RIGHT,y-18,p.rule,.8)
            p.text(LEFT,y,'Zero displacement',12.1,p.mute,'Medium')
        else:
            p.mark(LEFT+7,y-4,name,4.2)
            p.text(LEFT+22,y,name,12.2,p.ink,'Medium')
        for cx,(src,n) in zip(mids,groups):
            vals=[avg(data,'N3a',a,n,'rmsd',src) for a in DISPLAY]
            start=avg(data,'N3a',S16,n,'uncorrected',src)
            val=vals[k] if name else start
            observed=[v for v in vals if v is not None]+[start]
            if val is not None:
                low=min(observed);high=max(observed)
                tail=cx-63
                def pos(t):return tail+63*(t-low)/max(1.e-10,high-low)
                p.line(tail,y-4,tail+63,y-4,p.rule,1.6)
                p.line(pos(start),y-8,pos(start),y,p.mute,.8)
                tone=p.color[name] if name else p.mute
                p.dot(pos(val),y-4,3.7,tone,p.bg,.7)
                p.text(cx+61,y,num(val,4),12.1,p.blue if val==low else p.ink if name else p.mute,
                       'Strong' if val==low else 'Main','r')
            else:p.text(cx+61,y,'—',12.1,p.mute,'Main','r')
    p.line(396,544,396,789,p.rule,.8)
    p.text(LEFT,820,'Each strip spans its column minimum to maximum. Left is better. The tick marks a zero displacement. A dash indicates a case beyond the dense heap budget.',
           11.6,p.mute,maxw=INNER)

def figure3(data,dark):
    p=Page(3,dark,'Slot budget, vertex order and displacement error',
           'N3b compares every unordered pair with a fixed two-layer Dense-TriMul teacher. N3a scores displacement vectors directly on perturbed geometries.')
    rank_lines(p,48,158,343,277,512,'A')
    rank_lines(p,418,158,343,277,2048,'B')
    p.line(786,143,786,477,p.rule)
    for x,label,col,rand in [(48,'3D Morton order',p.blue,False),(217,'Random order',p.warm,True)]:
        p.line(x,446,x+26,446,col,2.,[5,3] if rand else [])
        if rand:p.polygon([(x+8,446),(x+13,441),(x+18,446),(x+13,451)],col)
        else:p.dot(x+13,446,3.6,col)
        p.text(x+35,450,label,11.6,p.ink,'Medium')
    p.text(398,450,'Whiskers span the three seed means over both structures.',11.4,p.mute,maxw=366)
    p.text(48,476,'These errors describe the fitted models on the finite test set. They do not establish an approximation lower bound.',11.5,p.mute,maxw=710)
    x=811
    p.heading(x,158,'C','All N3b students',RIGHT-x,'Relative error, %')
    p.text(x,186,'Model',11.3,p.mute,'Medium')
    p.text(1097,186,'512',11.2,p.mute,'Medium','r')
    p.text(1184,186,'2,048',11.2,p.mute,'Medium','r')
    p.line(x,194,RIGHT,194,p.rule,.8)
    order=('SchurOp-8','Random-8',S16,'Random-16',S32,'Random-32','Global-16',STANDARD,FAST,LOW,MIX,ATTN)
    for i,name in enumerate(order):
        y=213+i*23.4
        if name==S16:p.rect(x,y-15,RIGHT-x,22,p.soft)
        if i in (2,4,6,10):p.line(x,y-15.5,RIGHT,y-15.5,p.rule,.6)
        c=p.blue if name.startswith('SchurOp') else p.warm if name.startswith('Random') else p.ink
        p.text(x+7,y,name,12,c,'Medium')
        for b,n in zip([1097,1184],[512,2048]):
            vals=[avg(data,'N3b',m,n,'relative') for m in order]
            best=vals[i]==min(vals)
            p.text(b,y,num(100*vals[i],3),12.2,p.blue if best else p.ink,'Strong' if best else 'Main','r')
    p.line(LEFT,495,RIGHT,495,p.rule,1.)
    displacement_table(p,data)
    return p.save()

def systems_plot(p,data,x,y,w,h,field,letter):
    size=field=='step_active'
    p.heading(x,y,letter,'Peak active update memory' if size else 'One supervised AdamW update',w,
              'MB   /   logarithmic axes' if size else 'ms   /   logarithmic axes')
    traces={}
    for name in DISPLAY:
        t=[systems_point(data,name,n) for n in ORDERS]
        traces[name]=[(v['n'],v[field]*(1.e-6 if size else 1.)) for v in t if v and field in v]
    nums=[v for curve in traces.values() for _,v in curve]
    xspan=(215,1330000,[256,1024,4096,16384,65536,262144,1048576])
    yspan=axis_log(nums,6)
    xx,yy=axes(p,(x+55,y+25,w-78,h-76),xspan,yspan,
               xlabels=['256','1,024','4,096','16,384','65,536','262k','1.05M'],xlog=True,ylog=True)
    for name,points in traces.items():
        anchors=[(xx(u),yy(v)) for u,v in points]
        p.curve(anchors,p.color[name],2.2 if name==S16 else 1.5)
        for a,b in anchors:p.mark(a,b,name,3.55)
    p.text(x+w/2,y+h-10,'Sites per graph',11.5,p.mute,'Medium','c')

def cost_table(p,data):
    p.heading(LEFT,551,'C','Same SchurOp-16 coefficients at 1,048,576 sites',635)
    columns=[323,408,494,579,683]
    for x,label in zip(columns,['Fwd, ms','Step, ms','Active, MB','Total, MB','Grad., ppm']):
        p.text(x,586,label,11.0,p.mute,'Medium','r')
    p.text(LEFT,586,'Numerical path',11.0,p.mute,'Medium')
    p.line(LEFT,596,683,596,p.rule,.8)
    modes=[(S16,'fp32','Two-slice, fixed grid'),(FAST,'fp32','One-slice, float sums'),(STANDARD,'fp32','FP32 autograd'),(LOW,'bf16','BF16 autograd')]
    rows=[systems_point(data,m,1048576,d) for m,d,_ in modes]
    for j,((name,_,title),r) in enumerate(zip(modes,rows)):
        y=622+32*j
        if not j:p.rect(LEFT,y-20,635,30,p.soft)
        p.text(LEFT+6,y,title,12.4,p.blue if not j else p.ink,'Medium')
        values=[ms(r['forward_ms']),ms(r['step_ms']),num(r['step_active']/1.e6,0),
                num(r['step_combined']/1.e6,0),ms(r.get('gradient_ppm')) if name!=STANDARD else 'ref.']
        for pos,txt in zip(columns,values):
            p.text(pos-3,y,txt,12.4,p.ink,'Medium' if not j else 'Main','r',maxw=77)
    p.line(LEFT,730,683,730,p.rule,.8)
    a,b=rows[0],rows[3]
    ratio=a['step_ms']/b['step_ms'];gap=a['step_ms']-b['step_ms']
    p.text(LEFT,769,num(ratio,2)+'×',28,p.blue,'Strong')
    p.text(167,752,'Two-slice step time divided by BF16 step time',12.4,p.ink,'Medium',maxw=510)
    p.text(167,771,'Signed difference of '+f'{gap:+,.1f}'+' ms per update. Gradient drift uses the FP32 state as reference.',
           11.4,p.mute,maxw=510)

def parity_grid(p):
    x=732
    p.heading(x,551,'D','Fitted parity against the two CPU paths',RIGHT-x,'ppm')
    cols=[924,996,1110,1181]
    p.text(x+3,591,'Sites',11.1,p.mute,'Medium')
    for center,txt in ((961,'MLX CPU'),(1145,'PyTorch CPU')):
        p.text(center,578,txt,11.6,p.ink,'Medium','c')
    for pos,k in zip(cols,['Output','Gradient']*2):
        p.text(pos,596,k,10.6,p.mute,'Main','r')
    p.line(x,604,RIGHT,604,p.rule,.8)
    for i,n in enumerate([256,512,1024,2048,4096]):
        d=read(path_for(S16,'fp32',n))
        y=626+i*28
        p.text(x+3,y,num(n,0),12.1,p.ink,'Medium')
        values=[max(r['cpu'][b]['loss_'+k] for r in d['rows']) for b in ('mlx','torch') for k in ('output','gradient')]
        for pos,value in zip(cols,values):
            tint=blend(p.bg,p.teal if value<2. else p.warm,.12+.17*min(value/3.,1.))
            p.rect(pos-61,y-17,67,25,tint)
            p.text(pos,y,num(value,3),12.,p.ink,'Medium','r')
    p.text(x+3,766,'Largest relative error across three selected states per cell.',11.4,p.mute,maxw=449)
    for offset,color,label in [(3,p.teal,'Below 2 ppm'),(186,p.warm,'At least 2 ppm')]:
        p.rect(x+offset,778,11,11,blend(p.bg,color,.5))
        p.text(x+offset+19,788,label,11,p.ink,'Medium')

def figure4(data,dark):
    p=Page(4,dark,'Scaling and the cost of deterministic reductions',
           'Prepared N2 updates on an M4 Pro. Baselines use compiled FP32. SchurOp uses two FP16 slices, reversible int32 coupling and fixed-grid reductions.')
    p.key(149)
    p.line(LEFT,167,RIGHT,167,p.rule,.8)
    systems_plot(p,data,48,195,552,276,'step_ms','A')
    systems_plot(p,data,643,195,557,276,'step_active','B')
    p.text(LEFT,497,'Lines end at the last timed step. The private pair heap has an 8 GB limit. The largest graph uses a real scan. The other graphs use amorphous silicon.',
           11.6,p.mute,maxw=INNER)
    p.line(LEFT,520,RIGHT,520,p.rule)
    cost_table(p,data);p.line(710,542,710,789,p.rule,.8);parity_grid(p)
    p.text(LEFT,821,'Total memory charges peak resident pages, active arrays and device cache. The CPU grid compares both the raw predictions and the gradient of the supervised loss.',
           11.6,p.mute,maxw=INNER)
    return p.save()
