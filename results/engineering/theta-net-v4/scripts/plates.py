# (c) 2026 Vlad-Andrei Pomirleanu
"""Publication graphics in physical points. Render both palettes from the same functions."""
from pathlib import Path
import math,io,subprocess,tempfile
import numpy as np
from statistics import median,mean
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from PIL import Image,PngImagePlugin
from limits import CREDIT as AUTHOR,ROOT,space
from checks import ensure as require,checked_strings
from seal import read,record,QUAL
from summary import OUT,SAMPLES,THETA,EQUI,VECTOR,GEO,MIX,DENSE,FAMILIES,tag_key,BUDGET
SLUGS=('fig1_measured_frontier','fig2_assembly_and_chromatin','fig3_solid_surface_chirality','fig4_tangent_and_parity')
W,H=1200,816
FONT="/System/Library/Fonts/HelveticaNeue.ttc"
for name,idx in (("Main",0),("Strong",1),("Medium",10)):
    pdfmetrics.registerFont(TTFont(name,FONT,subfontIndex=idx))
LIGHT=("#86558D","#8D692A","#09816C","#535AAE","#CB562A","#135ED0")
DARK=("#CC96DD","#DAC274","#60DBAD","#A5A6FF","#FF915D","#74B6FF")
LINEAGE=FAMILIES
TITLES={DENSE:'Dense Pairformer',MIX:'Pairmixer',EQUI:'EGNN',VECTOR:'EquivVec-Net',GEO:'GeoLinFormer',THETA:'Θ-Net v4'}
def blend(a,b,t):
    return "#"+"".join(f"{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}" for i in (1,3,5))
def fmt(x,places=3):
    return "-" if x is None else f"{x:.{places}f}"
def cross(a,b,pad=.5):
    return a[0]<b[2]+pad and b[0]<a[2]+pad and a[1]<b[3]+pad and b[1]<a[3]+pad

class Page:
    def __init__(self,id,dark,folder,title,subtitle,proof):
        self.dark=dark
        self.id=id
        self.folder=Path(folder)
        self.bg,self.ink,self.mute,self.rule,self.teal,self.warm=(
            ("#141618","#F3F4F6","#ACB4C0","#36404B","#61D9B6","#FF996A") if dark else
            ("#FFFFFF","#1B2333","#536073","#D4DCE4","#007F69","#B84B2A"))
        self.colors=dict(zip(LINEAGE,DARK if dark else LIGHT,strict=True))
        self.blue,self.orange=self.colors[THETA],self.colors[GEO]
        self.pale=blend(self.bg,self.blue,.085)
        self.buf=io.BytesIO()
        self.c=Canvas(self.buf,pagesize=(W,H),pageCompression=1,initialFontName="Main",invariant=1)
        self.c.setAuthor(AUTHOR)
        self.c.setCreator(AUTHOR)
        self.c.setProducer(AUTHOR)
        self.c.setTitle(title+" / "+AUTHOR)
        self.c.setSubject("Θ-Net v4 / "+AUTHOR)
        self.c.setKeywords(AUTHOR)
        self.rect(0,0,W,H,self.bg)
        self.boxes=[]
        self.title=title
        self.proof=proof
        self.c.setLineCap(1)
        self.c.setLineJoin(1)
        # A triangular section serves as the registration mark on all pages.
        pts=[(46,31),(53,18),(61,31),(46,31)]
        self.curve(pts,self.blue,1.4)
        for x,y in pts[:-1]:self.dot(x,y,2.4,self.blue)
        self.text(74,30,"Θ-Net v4",14,self.ink,"Strong")
        self.text(166,29,("SCALING","STRUCTURE","METROLOGY","VERIFICATION")[id-1],10,self.blue,"Strong")
        self.text(1156,29,f"FIGURE    {id:02d}    /    04",10,self.mute,"Medium","r")
        self.line(44,46,1156,46,self.rule)
        self.text(44,85,title,31,self.ink,"Strong",maxw=1110)
        self.text(44,111,subtitle,14,self.mute,maxw=1110)
        self.line(44,769,1156,769,self.rule)
        source="DEVELOPMENT GEOMETRY    /    LAYOUT CHECK" if proof else "Apple M4 Pro    /    results/theta_v4_measurements.json"
        self.text(44,794,source,10,self.warm if proof else self.mute,"Medium")
        self.text(1156,794,AUTHOR,10,self.mute,"Main","r")

    def extent(self,x,y,s,size,font,align):
        width=pdfmetrics.stringWidth(s,font,size)
        left=x-width*({"l":0,"r":1,"c":.5}[align])
        return (left,y-.81*size,left+width,y+.23*size)
    def free(self,box,pad=.3):
        return min(box[:2])>=0 and box[2]<=W and box[3]<=H and not any(cross(box,b,pad) for _,b in self.boxes)
    def text(self,x,y,s,size=11,color=None,font="Main",align="l",maxw=None):
        s=str(s)
        checked_strings(s)
        if maxw:size=min(size,maxw/max(.0001,pdfmetrics.stringWidth(s,font,1.)))
        if size<7.8:raise ValueError("Text under minimum "+s)
        box=self.extent(x,y,s,size,font,align)
        if not self.free(box):
            conflict=[k for k,b in self.boxes if cross(box,b)]
            raise ValueError(f"Overlap {self.id}/{s!r} with {conflict} at {box}")
        self.boxes.append((s,box))
        face=pdfmetrics.getFont(font).face
        missing=[z for z in s if ord(z) not in face.charToGlyph]
        require(not missing,"Missing Helvetica Neue glyph "+str(missing))
        self.c.setFillColor(HexColor(color or self.ink))
        self.c.setFont(font,size)
        self.c.drawString(box[0],H-y,s)
    def rect(self,x,y,w,h,fill):
        self.c.setFillColor(HexColor(fill))
        self.c.rect(x,H-y-h,w,h,stroke=0,fill=1)
    def line(self,x,y,u,v,col=None,width=1,dash=None):
        self.c.setStrokeColor(HexColor(col or self.rule))
        self.c.setLineWidth(width)
        self.c.setDash(dash or [])
        self.c.line(x,H-y,u,H-v)
        self.c.setDash([])
    def dot(self,x,y,r,col,stroke=None,width=1):
        self.c.setFillColor(HexColor(col))
        if stroke:
            self.c.setStrokeColor(HexColor(stroke));self.c.setLineWidth(width)
        self.c.circle(x,H-y,r,fill=1,stroke=int(bool(stroke)))
    def curve(self,pts,col,width=1.5,dash=None):
        if len(pts)<2:return
        self.c.setStrokeColor(HexColor(col));self.c.setLineWidth(width)
        self.c.setDash(dash or [])
        line=self.c.beginPath()
        line.moveTo(pts[0][0],H-pts[0][1])
        for x,y in pts[1:]:line.lineTo(x,H-y)
        self.c.drawPath(line)
        self.c.setDash([])
    def polygon(self,pts,col):
        self.c.setFillColor(HexColor(col))
        line=self.c.beginPath()
        line.moveTo(pts[0][0],H-pts[0][1])
        for x,y in pts[1:]:line.lineTo(x,H-y)
        line.close()
        self.c.drawPath(line,fill=1,stroke=0)
    def head(self,x,y,key,title,note="",w=536):
        self.text(x,y,key,15,self.blue,"Strong")
        self.text(x+26,y,title,15,self.ink,"Strong",maxw=w-29-pdfmetrics.stringWidth(note,"Main",10)-8)
        if note:self.text(x+w,y,note,10,self.mute,"Main","r")
    def key(self,x,y,col,label,w=148):
        self.line(x,y-3,x+21,y-3,col,2)
        self.dot(x+10.5,y-3,2.9,col)
        self.text(x+29,y,label,11,self.ink,"Medium",maxw=w-31)
    def metric(self,x,y,k,v,z,w=240,color=None):
        self.text(x,y,k,11,self.mute,"Medium",maxw=w)
        self.text(x,y+34,v,26,color or self.ink,"Strong",maxw=w)
        self.text(x,y+55,z,10.5,self.mute,maxw=w)
    def save(self):
        space(155000000)
        self.c.showPage()
        self.c.save()
        self.folder.mkdir(exist_ok=True,parents=True)
        base=SLUGS[self.id-1]+("_dark" if self.dark else "_light")
        pdf=self.buf.getvalue()
        if not self.dark:
            with (self.folder/(base+".pdf")).open("wb") as f:f.write(pdf)
        with tempfile.TemporaryDirectory(dir=ROOT/".work/tmp") as tmp:
            stem=Path(tmp)/"page"
            subprocess.run(["/opt/homebrew/bin/pdftoppm","-singlefile","-r","300","-png","-",str(stem)],input=pdf,check=True)
            meta=PngImagePlugin.PngInfo()
            meta.add_text("Author",AUTHOR)
            meta.add_text("Copyright",AUTHOR)
            meta.add_text("Title",self.title+" / "+AUTHOR,zip=False)
            with Image.open(stem.with_suffix(".png")) as im:
                with (self.folder/(base+".png")).open("wb") as f:im.save(f,"PNG",pnginfo=meta,dpi=(300,300))
        print("Rendered",base,len(self.boxes),"labels",flush=True)
        return dict(author=AUTHOR,figure=self.id,palette="dark" if self.dark else "light",labels=len(self.boxes),
                    collisions=0,minimum_font_pt=7.8,checked=True)

def mapping(lo,hi,a,b,log=False):
    if log:
        low=math.log(lo)
        return lambda x:a+(math.log(x)-low)*(b-a)/(math.log(hi)-low)
    return lambda x:a+(x-lo)*(b-a)/(hi-lo)


def label_order(n):
    if n==1000000:return '1,000,000'
    if n==1048576:return '1,048,576'
    return f'{n:,}'
def model(d,case,name=THETA):return d['cases'][case]['models'][name]
def value(d,case,k,name=THETA):
    item=model(d,case,name)
    return item.get('mean',{}).get(k)
def ink(p,name):return p.colors[name]
def compact(z):
    if z is None:return '—'
    if abs(z)>=100:return f'{z:.1f}'
    if abs(z)>=10:return f'{z:.2f}'
    return f'{z:.3f}'
def order_axis(p,x,y,w,x0,x1,ticks):
    px=mapping(x0,x1,x,x+w,True)
    p.line(x,y,x+w,y,p.rule)
    for k,s in ticks:
        q=px(k);p.line(q,y,q,y+4,p.rule)
        p.text(q,y+19,s,10,p.mute,'Medium','c')
    return px
def figure1(d,q,dark,folder,proof):
    p=Page(1,dark,folder,'Reconstruction across six geometric operators',
       'Three fitted states per family. The clocks include geometric preparation and coordinate refinement. All reported orders contain measured sites.',proof)
    p.head(44,150,'a','Elapsed time by graph order','Seconds    /    log scales',535)
    p.head(626,150,'b','Accuracy at the largest measured orders','Three-seed means',530)
    ys=[(key,case) for key,case in d['cases'].items() if case['task'] in ('M1-Polymer','M1-AllAtom','M2','M3','M4')]
    times=[v['time']['end_to_end_s'] for _,case in ys for name,v in case['models'].items() if name in FAMILIES and v['status']=='complete']
    high=max(1,math.ceil(math.log10(max(times))))
    low=min(-1,math.floor(math.log10(min(times))))
    py=mapping(10.**low,10.**high,369,189,True)
    px=order_axis(p,98,369,455,3000,1370000,[(4096,'4k'),(32768,'32k'),(131072,'131k'),(524288,'524k'),(1048576,'1.05M')])
    for i in range(low,high+1):
        a=py(10.**i)
        p.line(98,a,553,a,p.rule,.65);p.text(88,a+3,f'{10.**i:g}',10,p.mute,'Medium','r')
    for name in FAMILIES:
        for tag in ('M1-Polymer','M1-AllAtom','M2','M3','M4'):
            points=[]
            for key,case in ys:
                v=case['models'][name]
                if case['task']==tag and v['status']=='complete':
                    points.append((px(case['sites']),py(v['time']['end_to_end_s'])))
            points.sort()
            col=ink(p,name)
            if tag in ('M3','M4'):p.curve(points,col,2.4 if name==THETA else 1.35,[4,3] if tag=='M3' else None)
            for x,y in points:
                if tag=='M3':p.rect(x-2.55,y-2.55,5.1,5.1,col)
                elif tag.startswith('M1'):p.polygon([(x-3.5,y),(x,y-3.5),(x+3.5,y),(x,y+3.5)],col)
                elif tag=='M2':p.curve([(x-3.25,y+3.),(x,y-3.5),(x+3.25,y+3.),(x-3.25,y+3.)],col,1.25)
                else:p.dot(x,y,3.8 if name==THETA else 3.1,col,p.bg,.75)
    p.text(98,417,'Diamonds   M1       Triangles   M2       Squares   M3       Circles   M4',10.6,p.mute,maxw=478)
    cols=[('M1-Polymer/7K00','rmsd','M1-P','Å'),('M1-AllAtom/4V88','rmsd','M1-A','Å'),
        ('M2/genome','rho','M2','ρ'),('M3/262144','rmsd','M3','Å'),('M4/1048576','drmsd','M4','dRMSD')]
    p.text(626,183,'Family',11,p.mute,'Medium')
    for i,(_,_,label,u) in enumerate(cols):
        x=797+79*i
        p.text(x,182,label,11.5,p.ink,'Medium','c');p.text(x,197,u,9.5,p.mute,'Main','c')
    p.line(626,206,1156,206)
    for row,name in enumerate(FAMILIES):
        y=227+29*row
        if name==THETA:p.rect(621,y-17,535,25,p.pale)
        p.dot(631,y-4,3.7,ink(p,name))
        p.text(644,y,TITLES[name],11.4,p.ink,'Strong' if name==THETA else 'Medium',maxw=112)
        for i,(case,k,*_) in enumerate(cols):
            v=value(d,case,k,name)
            p.text(797+79*i,y,compact(v),11.7,p.mute if v is None else p.ink,'Medium','c',maxw=71)
    p.text(626,399,'M1 and M3 use proper RMSD. M2 uses the rank correlation of probe distances.',10.5,p.mute,maxw=529)
    p.text(626,417,'M4 uses scan units. A dash marks an order above the measured pair limit.',10.5,p.mute,maxw=529)
    p.line(44,441,1156,441)
    p.head(44,474,'c','Supervised updates on the training surface','1,048,576 vertices',535)
    p.head(626,474,'d','Allocation boundary on the local device',f'{BUDGET/1.e9:.2f} GB pair heap',530)
    rows=sorted(d['steps'].items(),key=lambda z:z[1]['seconds'])
    cap=max(v['seconds'] for _,v in rows)
    maxmem=max(v['max_active'] for _,v in rows)
    for x,s in [(44,'Family'),(186,'Time per update'),(399,'Peak active memory')]:p.text(x,506,s,10.5,p.mute,'Medium')
    for j,(name,row) in enumerate(rows):
        y=541+j*44;col=ink(p,name)
        p.text(44,y,TITLES[name],12,p.ink,'Medium',maxw=135)
        for left,width,z,m,txt in [(186,120,row['seconds'],cap,f'{row["seconds"]:.3f} s'),(399,101,row['max_active'],maxmem,f'{row["max_active"]/1.e6:.1f} MB')]:
            p.rect(left,y-10,width,9,blend(p.bg,p.rule,.7))
            p.rect(left,y-10,max(.9,width*z/m),9,col)
            p.text(left+width+9,y,txt,11,p.ink,'Medium',maxw=74)
    p.text(44,710,'One update evaluates every site, accumulates the parameter gradient and applies Adam.',10.9,p.mute,maxw=537)
    p.text(44,730,'The step clock starts after the measured inputs and supervision have been prepared.',10.9,p.mute,maxw=537)
    p.text(626,506,'Largest completed order',10.7,p.mute,'Medium')
    p.text(1156,506,'First failed order',10.7,p.mute,'Medium','r')
    for j,name in enumerate((DENSE,MIX)):
        y=540+76*j;n=d['heap'][name];color=ink(p,name)
        p.text(626,y,name,12.5,p.ink,'Medium')
        p.text(1156,y,f'{n+1:,} sites',13.5,color,'Strong','r')
        p.rect(626,y+10,373,11,p.rule)
        p.rect(626,y+10,n/max(d['heap'].values())*373,11,color)
        p.text(1009,y+20,f'{n:,}',11,p.ink,'Medium')
    p.line(626,661,1156,661)
    p.text(626,688,'The second pair buffer failed to allocate at the next order.',12.5,p.ink,'Medium')
    p.text(626,710,'The heap limits cover two resident pair tables with widths rounded to eight sites.',10.9,p.mute,maxw=527)
    p.text(626,730,'Physical exhaustion of the 24 GB host was outside the memory guard.',10.9,p.mute,maxw=527)
    return p.save()

def sample_data(tag,slug,proof):
    location=ROOT/'.work/proof/samples' if proof else SAMPLES
    with np.load(location/(tag+'_'+slug+'.npz'),allow_pickle=False) as src:
        return {k:src[k] for k in src.files}
def project(data,rect):
    x,y,w,h=rect
    u=data.astype('d')
    u-=u.mean(0)
    _,_,q=np.linalg.svd(u,full_matrices=False)
    if q.shape!=(3,3):q=np.eye(3)
    if np.linalg.det(q)<0:q[2]*=-1
    v=u@q.T
    low=v.min(0);high=v.max(0)
    scale=min(w/max(1.e-6,high[0]-low[0]),h/max(1.e-6,high[1]-low[1]))
    xy=(v[:,:2]-(low+high)[:2]*.5)*scale+np.array([x+w*.5,y+h*.5])
    return xy,(v[:,2]-low[2])/max(1.e-8,high[2]-low[2]),q
def circles(p,xy,colors,sizes):
    # Collect same-shade discs in one vector path, ordered from back to front.
    for shade,r,take in colors:
        if not len(take):continue
        path=p.c.beginPath()
        for x,y in xy[take]:path.circle(round(float(x),2),round(H-float(y),2),r*sizes)
        p.c.setFillColor(HexColor(shade));p.c.drawPath(path,stroke=0,fill=1)
def cloud(p,data,rect,r=.8,group=None,norm=None,col=None):
    xy,z,q=project(data,rect)
    palette=[col or p.blue] if group is None else [p.blue,p.teal,p.warm,ink(p,VECTOR),ink(p,DENSE),ink(p,MIX)]
    keys=group%len(palette) if group is not None else np.zeros(len(xy),'i')
    dep=np.floor(15.*z).astype('i')
    if norm is not None:
        light=(norm@q.T)@np.array([-.31,-.59,.66])
        shade=np.clip((.46+.47*light+.23*z)*8,0,7).astype('i')
    else:shade=np.clip((.31+.68*z)*8,0,7).astype('i')
    layers=[]
    for j in np.unique(dep):
        m=np.flatnonzero(dep==j)
        for k in np.unique(keys[m]):
            idx=m[keys[m]==k]
            for s in np.unique(shade[idx]):
                t=idx[shade[idx]==s]
                color=blend(p.bg,palette[k],.18+.82*s/7)
                layers.append((color,.75+.34*j/15,t))
    circles(p,xy,layers,r)
def compare_cloud(p,d,x,y,w,h,optical=False):
    a,b=d['reference'],d['pred']
    _,_,q=project(a,(0,0,w,h))
    a=(a-a.mean(0))@q.T;b=(b-b.mean(0))@q.T
    allz=np.vstack((a,b));lo=allz.min(0);hi=allz.max(0)
    k=min((w-10)/(hi[0]-lo[0]),(h-10)/(hi[1]-lo[1]))
    for panel,points in enumerate((a,b)):
        u,v=w*panel+18*panel+x,y
        xy=(points[:,:2]-(lo+hi)[:2]*.5)*k+np.array([u+w/2,v+h/2])
        z=(points[:,2]-lo[2])/max(hi[2]-lo[2],1.e-8)
        depth=np.floor(z*23).astype('i')
        if optical:
            norm=d['normals' if panel else 'reference_normals']@q.T
            s=np.clip((.55+.25*z+(norm@np.array([-.35,-.65,.57]))*.44)*15,0,15).astype('i')
            base=[p.blue if panel else p.teal];key=np.zeros(len(z),'i')
        else:
            base=[p.blue,p.teal,p.warm,ink(p,VECTOR),ink(p,DENSE)]
            s=np.floor(z*15).astype('i');key=d['chains']%5
        layers=[]
        for j in range(24):
            ids=np.flatnonzero(depth==j)
            for c in np.unique(key[ids]):
                idx=ids[key[ids]==c]
                for h0 in np.unique(s[idx]):
                    m=idx[s[idx]==h0]
                    col=blend(p.bg,base[c],.21+.79*h0/15.)
                    layers.append((col,.8+.32*j/23,m))
        circles(p,xy,layers,.86 if optical else .91)
def scatter_fish(p,d,x,y,w,h,col):
    z=d['fish_d']*.001
    top=np.maximum(np.ceil(np.max(z,axis=0)*2.)*.5,.5)
    for t in (0.,.5,1.):
        p.line(x,y+h*(1.-t),x+w,y+h*(1.-t),p.rule,.6)
        p.text(x-8,y+h*(1.-t)+3,f'{top[1]*t:g}',9.2,p.mute,'Main','r')
        p.text(x+w*t,y+h+16,f'{top[0]*t:g}',9.2,p.mute,'Main','c')
    p.line(x,y,x,y+h)
    u=x+z[:,0]/top[0]*w;v=y+h-z[:,1]/top[1]*h
    p.c.saveState();p.c.setFillAlpha(.52)
    for a,b in zip(u,v):p.dot(a,b,1.24,col)
    p.c.restoreState()
    p.text(x+w/2,y+h+33,'Imaging distance (µm)',10,p.mute,'Main','c')
def figure2(d,q,dark,folder,proof):
    a=sample_data('M1-AllAtom','7K00',proof)
    b=sample_data('M2','chr2',proof);c=sample_data('M2','genome',proof)
    p=Page(2,dark,folder,'Assembly geometry and chromosome territories',
        'Each comparison uses the first registered state. Error summaries combine all three seeds. Imaging covers measured probes on individual chromosomes.',proof)
    n=d['cases']['M1-AllAtom/7K00']['sites']
    p.head(44,150,'a','Intact ribosomal assembly','7K00    /    '+label_order(n)+' heavy atoms',714)
    p.head(795,150,'b','Chromosome 2 probes','One measured trace',361)
    p.text(210,179,'Cryo-EM reference',12,p.ink,'Medium','c')
    p.text(582,179,'Properly aligned reconstruction',12,p.ink,'Medium','c')
    compare_cloud(p,a,44,186,346,204)
    p.text(44,411,'The same atoms appear in each view. Color distinguishes chain groups. Depth controls shading.',10.7,p.mute,maxw=704)
    m=model(d,'M1-AllAtom/7K00')['mean']
    text=f'RMSD    {m["rmsd"]:.3f} Å       Distance agreement    {m["agreement"]:.3f}       Interface F1    {m["interface_f1"]:.3f}       Bond MAE    {m["bond_mae"]:.3f} Å'
    p.text(44,435,text,11.7,p.ink,'Medium',maxw=699)
    ref=b['reference'];guess=b['aligned'];idx=np.argsort(b['probe'])
    xy,_,_=project(np.vstack((ref,guess)),(824,199,305,175))
    for j,(color,label) in enumerate(((p.teal,'Imaging'),(p.blue,'Reconstruction'))):
        p.key(802+j*151,178,color,label,178)
        pts=xy[j*len(ref):(j+1)*len(ref)][idx]
        p.curve(pts,color,1.2)
        for x,y in pts:p.dot(x,y,2.4,color,p.bg,.45)
    p.text(795,411,f'{len(ref)} observed probes in the most complete trace, aligned in 3D.',10.7,p.mute,maxw=358)
    p.text(795,435,'The lines connect consecutive measured probes.',11.4,p.ink,'Medium',maxw=357)
    p.line(44,459,1156,459)
    for j,(slug,title,data,color) in enumerate([('chr2','Chromosome 2 at 1 kb',b,p.blue),('genome','Whole genome at 3 kb',c,p.teal)]):
        origin=44+572*j
        case='M2/'+slug;m=model(d,case)['mean']
        p.head(origin,490,'cd'[j],title,label_order(d['cases'][case]['sites'])+' loci',535)
        p.text(origin,516,'Spatial projection',10.7,p.mute,'Medium')
        cloud(p,data['pred'],(origin+5,532,244,154),.87,group=data['chains'] if j else None,col=color)
        p.text(origin+305,516,'Reconstructed distance (µm)',10.7,p.mute,'Medium',maxw=223)
        scatter_fish(p,data,origin+307,532,211,129,color)
        p.text(origin,721,f'ρ   {m["rho"]:.3f}       r   {m["pearson"]:.3f}       {round(m["probes"]):,} probes       {round(m["fish_pairs"]):,} measured pairs',12,p.ink,'Medium',maxw=531)
        p.text(origin,744,f'Loop F1    {m["loop_f1"]:.5f}       Excess hits    {m["excess"]:+.2f}       Steric clashes    {100*m["clash"]:.2f}%',10.9,p.mute,maxw=529)
    return p.save()

def figure3(d,q,dark,folder,proof):
    surf=sample_data('M4','1048576',proof);chain=sample_data('R1','continuity',proof)
    p=Page(3,dark,folder,'Local order, surface shape and handedness',
          'The cell and scan use physical reference coordinates. The four-symbol chain uses only its primary sequence for reconstruction.',proof)
    p.head(44,150,'a','Amorphous silicon','262,144 atoms    /    0.1 Å shells',535)
    p.head(626,150,'b','Scanned surface','1,048,576 measured vertices',530)
    silicon='M3/262144'
    z=model(d,silicon)
    curves=[(p.mute,z['reference_g'],'Reference'),(ink(p,EQUI),model(d,silicon,EQUI)['g'],'EGNN'),(p.blue,z['g'],'Θ-Net v4')]
    bound=math.ceil(max(max(v) for _,v,_ in curves))
    px=mapping(0.,15.,89,559);py=mapping(0.,bound,363,202)
    for k in range(3):
        value0=bound*k*.5
        p.line(89,py(value0),559,py(value0),p.rule,.7)
        p.text(78,py(value0)+3,f'{value0:g}',9.7,p.mute,'Medium','r')
    for k in (0,3,6,9,12,15):p.text(px(k),381,str(k),9.7,p.mute,'Medium','c')
    p.text(324,400,'Pair separation (Å)',10.5,p.mute,'Medium','c')
    p.text(44,183,'g(r)',11.2,p.ink,'Medium')
    for k,(color,v,label) in enumerate(curves):
        p.key(115+139*k,183,color,label,136)
        p.curve([(px(.05+.1*i),py(val)) for i,val in enumerate(v)],color,2.1 if k==2 else 1.4,[4,3] if k==0 else None)
    a=z['mean']
    p.text(44,429,f'RMSD    {a["rmsd"]:.4f} Å        Bond MAE    {a["bond_mae"]:.4f} Å        Integrated error    {a["rdf_l1"]:.3f} Å',11.5,p.ink,'Medium',maxw=533)
    p.text(44,450,f'The strain statistic averages longitudinal errors on spans of at least 15 Å. RMS    {a["strain"]:.5f}',10.6,p.mute,maxw=532)
    p.text(750,181,'Measured',11.5,p.teal,'Medium','c')
    p.text(1029,181,'Reconstructed',11.5,p.blue,'Medium','c')
    compare_cloud(p,surf,625,194,254,208,True)
    a=model(d,'M4/1048576')['mean']
    p.text(626,429,f'RMSD    {a["rmsd"]:.4f}       dRMSD    {a["drmsd"]:.4f}       Mean normal cosine    {a["normal_cosine"]:.4f}',11.5,p.ink,'Medium',maxw=527)
    p.text(626,450,'Distances use scan units. Surface samples retain the measured face orientation.',10.6,p.mute,maxw=530)
    p.line(44,474,1156,474)
    p.head(44,506,'c','Covalent orientation on R1','Proper rotation only',535)
    p.head(626,506,'d','Grouped contact recovery','R1 and R2 continuity',530)
    c=np.argsort(chain['index']);n=len(c)
    xy,_,_=project(np.vstack((chain['reference'][c],chain['pred'][c])),(60,550,207,148))
    for j,(color,label) in enumerate(((p.teal,'Reference'),(p.blue,'Fold'))):
        line=xy[j*n:(j+1)*n]
        p.key(44+j*128,534,color,label,125)
        p.curve(line,color,1.8)
        for k,pos in enumerate(line):
            p.dot(*pos,2.45 if k in (0,n-1) else 1.67,color,p.bg,.45)
    p.text(44,731,f'First measured chain    /    {n} sites',10.6,p.mute,'Medium',maxw=238)
    p.text(303,534,'Reflection rate',11.5,p.ink,'Medium')
    a=model(d,'R1/continuity')['mean'];b=model(d,'R1/continuity',tag_key(THETA,'chirality'))['mean']
    for j,(label,rate,color) in enumerate([('Without dihedrals',b['reflected'],p.mute),('Covalent decision',a['reflected'],p.blue)]):
        y=566+j*61
        p.text(303,y,label,11.3,p.ink,'Medium',maxw=176);p.text(558,y,f'{100*rate:.1f}%',12,color,'Strong','r')
        p.rect(303,y+12,255,12,p.rule);p.rect(303,y+12,255*rate,12,color)
        p.line(354,y+8,354,y+28,p.warm,1.4)
    p.text(303,685,'Orange marks the 20% threshold.',10.6,p.warm,'Medium',maxw=275)
    p.text(303,711,f'Proper RMSD    {a["rmsd"]:.3f} Å',11.7,p.ink,'Medium')
    p.text(303,731,'The reflection test uses the full chain.',10.6,p.mute,maxw=265)
    p.text(626,539,'Family',10.7,p.mute,'Medium')
    for x,label in [(840,'Hits'),(937,'Calls'),(1036,'F1'),(1149,'R2 bond MAE')]:
        p.text(x,539,label,10.7,p.mute,'Medium','r')
    p.line(626,549,1156,549)
    for j,name in enumerate(FAMILIES):
        a=model(d,'R1/continuity',name)['mean'];v=value(d,'R2/continuity','bond_mae',name)
        y=570+j*26
        if name==THETA:p.rect(621,y-16,535,23,p.pale)
        p.dot(631,y-4,3.2,ink(p,name));p.text(644,y,TITLES[name],11.4,p.ink,'Medium')
        for xx,z0 in zip((840,937,1036,1149),(f'{a["hits"]:.2f}',f'{a["calls"]:.1f}',f'{a["f1"]:.5f}',f'{v:.5f} Å')):
            p.text(xx,y,z0,11.4,p.ink,'Medium','r')
    p.text(626,731,'Counts average three seeds. Repeated inputs share one set of predicted contacts.',10.6,p.mute,maxw=523)
    return p.save()
def figure4(d,q,dark,folder,proof):
    p=Page(4,dark,folder,'A direct test of the per-site differential',
          'Measured vertex features drive every calculation. The rank certificate covers one routed layer and gives a lower bound for the full operator.',proof)
    p.head(44,150,'a','Disjoint tangent blocks','32,768 measured vertices',535)
    p.head(626,150,'b','Restriction of the stress functional','4,096-site witnesses',530)
    rank=q['rank']
    p.metric(44,182,'Independent columns',f'{rank["sum"]:,}','From 20 final-layer blocks',235,p.blue)
    p.metric(321,182,'Nonzero gradient blocks',f'{q["million"]["live_blocks"]} / 182','1,048,576-vertex update',236,p.teal)
    r=rank['blocks']
    top=max(v['condition_ratio'] for v in r)
    p.text(47,259,'Smallest to largest singular value per block',10.7,p.mute,'Medium')
    p.text(565,259,f'Peak    {top:.2e}',10.7,p.blue,'Medium','r')
    for k,v in enumerate(r):
        x=53+k*26;h=105.*v['condition_ratio']/max(top,1.e-12)
        p.rect(x,268,16,105,p.rule)
        p.rect(x,373-h,16,h,blend(p.teal,p.blue,k/19))
        if k in (0,4,9,14,19):p.text(x+8,391,str(k+1),9.7,p.mute,'Medium','c')
    p.line(49,373,568,373)
    p.text(307,410,'Routed block index',10.6,p.mute,'Medium','c')
    p.text(44,434,f'Each block has 4,096 columns. The smallest measured singular ratio is {min(v["condition_ratio"] for v in r):.2e}.',10.8,p.mute,maxw=533)
    p.text(626,183,'Graph',10.5,p.mute,'Medium')
    for x,label in [(860,'Direct vs reduced'),(995,'Field change'),(1151,'Error bound')]:p.text(x,183,label,10.4,p.mute,'Medium','r')
    p.line(626,194,1156,194)
    for j,tag in enumerate(('M1-Polymer','M1-AllAtom','M2','M3','M4')):
        ys=[v for v in q['stress'] if v['task']==tag]
        y=221+34*j
        p.text(626,y,tag,11.6,p.ink,'Medium')
        u=max(z['relative'] for z in ys)
        p.text(860,y,f'{u:.2e}',11.7,p.blue,'Strong','r')
        item=next(z for z in ys if z['width']==4)
        p.text(995,y,f'{item["field_change"]:.2e}',11.6,p.ink,'Medium','r')
        p.text(1151,y,f'{item["field_bound"]:.2e}',11.6,p.teal,'Medium','r')
    p.line(626,375,1156,375)
    p.text(626,397,'The first column measures relative arithmetic error on the same restricted coordinates.',10.7,p.mute,maxw=530)
    p.text(626,416,'The last two columns compare fine and coarse stress for groups of four sites.',10.7,p.mute,maxw=530)
    p.text(626,435,'A small contraction error does not imply a small change in the physical field.',10.7,p.mute,maxw=530)
    p.line(44,456,1156,456)
    p.head(44,489,'c','Metal agreement with two CPU calculations','Relative error in ppm',648)
    p.head(740,489,'d','Release checks','Frozen qualification',416)
    for j,k in enumerate(['Initial output','Initial gradient','Fitted output','Fitted gradient']):
        p.text(216+j*134,523,k,11.2,p.ink,'Medium','c',maxw=129)
    t=q['parity']
    for i,n in enumerate([16,257,1031,4099,8255]):
        y=546+31*i
        p.text(44,y+10,f'N = {n:,}',11.4,p.ink,'Medium')
        for j,(step,k) in enumerate(((0,'output'),(0,'gradient'),(160,'output'),(160,'gradient'))):
            z=max(v[k] for v in t if v['sites']==n and v['step']==step)*1.e6
            center=216+j*134
            p.rect(center-65,y-8,130,27,blend(p.bg,p.blue,.08+min(.42,z/4.)))
            p.text(center,y+10,f'{z:.3f}',11.9,p.ink,'Medium','c')
    p.text(44,715,'Each cell gives the larger error against MLX CPU and PyTorch CPU. The limit is 10 ppm.',11,p.mute,maxw=639)
    p.text(44,736,'The fitted state follows 160 updates. Norms include every trainable coefficient.',11,p.mute,maxw=638)
    results=[('Unit checks',f'{q["unit_count"]:,}'),('Rejected corruptions',str(len(q["corruptions"]))),
       ('Changed forward words',str(q["tile_errors"])),('Changed inverse words',str(q['inverse_errors'])),
       ('Changes after reference scrambling',str(sum(v['changed'] for v in q['scramble'].values()))),
       ('Network attempts',str(q['guard']['denied']))]
    for j,(key,z) in enumerate(results):
        y=529+j*31
        p.text(740,y,key,11.8,p.ink,'Medium')
        p.text(1154,y,z,13,p.teal,'Strong','r')
        p.line(740,y+10,1155,y+10,p.rule,.65)
    p.text(740,715,'Tile widths    64, 1,024 and 4,096 sites',11,p.mute,'Medium')
    p.text(740,736,'The SM75 path was unexecuted on Apple hardware.',11,p.mute,maxw=413)
    return p.save()

def inspect(folder,proofs):
    import re
    from PIL import Image
    out=[]
    for i,slug in enumerate(SLUGS,1):
        for suffix in ('_light.pdf','_light.png','_dark.png'):
            path=Path(folder)/(slug+suffix)
            if path.suffix=='.pdf':
                def check(cmd):return subprocess.check_output(['/opt/homebrew/bin/'+cmd,*(['-list'] if cmd=='pdfimages' else []),str(path)],text=True)
                info=check('pdfinfo')
                require(AUTHOR in info and re.search(r'Pages:\s+1\s',info),'Vector page')
                require(len(check('pdfimages').strip().splitlines())==2,'Embedded raster')
                faces=check('pdffonts').strip().splitlines()[2:]
                require(faces and all('HelveticaNeue' in f and 'TrueType' in f and 'yes' in f for f in faces),'Embedded face')
                body=subprocess.check_output(['/opt/homebrew/bin/pdftotext',str(path),'-'],text=True)
                checked_strings(body)
                precision=dict(images=0,fonts=faces,pages=1)
            else:
                with Image.open(path) as im:
                    require(im.size==(5000,3400),'300 dpi dimensions')
                    require(all(abs(v-300)<.1 for v in im.info['dpi']),'Sampling')
                    require(im.info['Author']==AUTHOR and im.info['Copyright']==AUTHOR,'Image attribution')
                    require(im.getpixel((0,0))[:3]==((20,22,24) if '_dark' in suffix else (255,255,255)),'Background')
                    precision=dict(dpi=300,size=list(im.size))
            proof=next(z for z in proofs if z['figure']==i and z['palette']==('dark' if '_dark' in suffix else 'light'))
            require(proof['collisions']==0 and proof['labels']>=20,'Label bounds')
            out.append(dict(author=AUTHOR,file=path.name,labels=proof['labels'],collisions=0,**precision))
    return out
def render(proof=False):
    if proof:raise ValueError('Use the separate layout witness')
    folder=ROOT/'figures';d=read(OUT);q=read(QUAL)
    rows=[]
    for f in [figure1,figure2,figure3,figure4]:
        for dark in (False,True):rows.append(f(d,q,dark,folder,False))
    record('results/plates.json',dict(proofs=rows,files=inspect(folder,rows)))
