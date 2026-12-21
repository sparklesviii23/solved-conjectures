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
from inputs import AUTHOR
from seal import ROOT,require
from summary import V2,V3,LINEAGE,PUBLIC
from funnel import STAGES

SLUGS=("fig1_ten_million_token_scaling","fig2_lineage_pareto_v3",
       "fig3_cohomology_chirality_contacts","fig4_public_and_heterogeneous_silicon")
W,H=1200,816
FONT="/System/Library/Fonts/HelveticaNeue.ttc"
for name,idx in (("Main",0),("Strong",1),("Medium",10)):
    pdfmetrics.registerFont(TTFont(name,FONT,subfontIndex=idx))
LIGHT=("#865875","#7C7B32","#839199","#965841","#803FA1","#46739F","#188576",
       "#47673B","#955A20","#775DA8","#0099AD","#D6532D","#1957DD")
DARK=("#C88CAF","#DDCF73","#94A0AF","#DEA294","#BB80EF","#85ADD3","#5ABBAA",
      "#93BC74","#DDAB5B","#AD9CD9","#4AD8DC","#FF936B","#77ABFF")

def blend(a,b,t):
    return "#"+"".join(f"{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}" for i in (1,3,5))
def fmt(x,places=3):
    return "-" if x is None else f"{x:.{places}f}"
def timefmt(ms):
    if ms>=1000:return f"{ms/1000:.2f} s"
    if ms>=100:return f"{ms:.1f} ms"
    return f"{ms:.2f} ms"
def order(n):
    if n==10485760:return "10M"
    if n>=1048576:return f"{n//1048576}M"
    if n>=1024:return f"{n//1024}k"
    return str(n)
def short(name):
    return name.replace("Theta-Net","Θ-Net")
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
        self.blue,self.orange=self.colors[V3],self.colors[V2]
        self.pale=blend(self.bg,self.blue,.085)
        self.buf=io.BytesIO()
        self.c=Canvas(self.buf,pagesize=(W,H),pageCompression=1,initialFontName="Main",invariant=1)
        self.c.setAuthor(AUTHOR)
        self.c.setCreator(AUTHOR)
        self.c.setProducer(AUTHOR)
        self.c.setTitle(title+" / "+AUTHOR)
        self.c.setSubject("Θ-Net v3 / "+AUTHOR)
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
        self.text(74,30,"Θ-Net v3",14,self.ink,"Strong")
        self.text(166,29,("SCALING","ACCURACY","GEOMETRY","VERIFICATION")[id-1],10,self.blue,"Strong")
        self.text(1156,29,f"FIGURE    {id:02d}    /    04",10,self.mute,"Medium","r")
        self.line(44,46,1156,46,self.rule)
        self.text(44,85,title,31,self.ink,"Strong",maxw=1110)
        self.text(44,111,subtitle,14,self.mute,maxw=1110)
        self.line(44,769,1156,769,self.rule)
        source="LAYOUT PROOF   /   SYNTHETIC VALUES" if proof else "Apple M4 Pro    /    results/theta_v3_measurements.json"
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
        self.c.showPage()
        self.c.save()
        self.folder.mkdir(exist_ok=True,parents=True)
        base=SLUGS[self.id-1]+("_dark" if self.dark else "_light")
        pdf=self.buf.getvalue()
        if not self.dark:
            with (self.folder/(base+".pdf")).open("xb") as f:f.write(pdf)
        with tempfile.TemporaryDirectory(dir=ROOT/".work/tmp") as tmp:
            stem=Path(tmp)/"page"
            subprocess.run(["/opt/homebrew/bin/pdftoppm","-singlefile","-r","300","-png","-",str(stem)],input=pdf,check=True)
            meta=PngImagePlugin.PngInfo()
            meta.add_text("Author",AUTHOR)
            meta.add_text("Copyright",AUTHOR)
            meta.add_text("Title",self.title+" / "+AUTHOR,zip=False)
            with Image.open(stem.with_suffix(".png")) as im:
                with (self.folder/(base+".png")).open("xb") as f:im.save(f,"PNG",pnginfo=meta,dpi=(300,300))
        print("Rendered",base,len(self.boxes),"labels",flush=True)
        return dict(author=AUTHOR,figure=self.id,palette="dark" if self.dark else "light",labels=len(self.boxes),
                    collisions=0,minimum_font_pt=7.8,checked=True)

def mapping(lo,hi,a,b,log=False):
    if log:
        low=math.log(lo)
        return lambda x:a+(math.log(x)-low)*(b-a)/(math.log(hi)-low)
    return lambda x:a+(x-lo)*(b-a)/(hi-lo)

def decimal(v):
    if v>=1.e6:return f"{v/1.e6:g}M"
    if v>=1000:return f"{v/1000:g}k"
    if 0<v<.0001:return f"10^{round(math.log10(v))}"
    return f"{v:g}"
def linear(data,n=4):
    a,b=min(data),max(data)
    spread=max(1.e-6,b-a)
    width=10**math.floor(math.log10(spread/n))
    step=next(k*width for k in (1,1.5,2,2.5,3,4,5,6,8,10) if width*k>=spread/n)
    lo,hi=math.floor(a/step),math.ceil(b/step)
    return [step*i for i in range(lo,hi+1)]
def logr(values):
    lo=math.floor(math.log10(min(values)))
    hi=math.ceil(math.log10(max(values)))
    inc=max(1,math.ceil((hi-lo)/5))
    return [10**i for i in range(lo,hi+inc,inc)]

def axes(p,box,xt,yt,xlim=None,ylim=None,logx=False,logy=False,xf=decimal,yf=decimal):
    a,b,w,h=box
    x=mapping(*(xlim or (min(xt),max(xt))),a,a+w,logx)
    y=mapping(*(ylim or (min(yt),max(yt))),b+h,b,logy)
    for t in yt:
        u=y(t)
        p.line(a,u,a+w,u,p.rule,.65)
        p.text(a-9,u+3.4,yf(t),10,p.mute,"Main","r")
    for t in xt:
        u=x(t)
        p.line(u,b+h,u,b+h+4,p.mute,.65)
        p.text(u,b+h+17,xf(t),10,p.mute,"Main","c")
    p.line(a,b,a,b+h,p.rule)
    p.line(a,b+h,a+w,b+h,p.mute,.75)
    return x,y

def scaling(d,p):
    g=d["grid"]
    for j,m in enumerate(LINEAGE):
        x=45+159*(j%7);y=145+22*(j//7)
        p.key(x,y,p.colors[m],short(m))
    p.text(1155,167,"Sites on x-axis",10,p.mute,"Main","r")
    for i,(name,field,units,divisor) in enumerate((
        ("Forward time","ms","ms",1.),("Supervised step","step_ms","ms",1.),
        ("Forward active memory","peak_bytes","GB",1.e9),("Step active memory","step_peak_bytes","GB",1.e9))):
        x0=44+571*(i%2)
        y0=207+213*(i//2)
        p.head(x0,y0,"ABCD"[i],name,units,538)
        series={m:sorted((int(n),r[field]/divisor) for n,r in g[m].items() if r.get(field) and r[field]>0) for m in LINEAGE}
        values=[v for curve in series.values() for _,v in curve]
        yt=logr(values)
        xt=[256,2048,16384,131072,1048576]
        end=1179648
        if not i%2:
            xt.append(10485760);end=13631488
        x,y=axes(p,(x0+52,y0+22,472,137),xt,yt,(212,end),(min(yt)*.77,max(yt)*1.3),True,True,order)
        for j,m in enumerate(LINEAGE):
            color=p.colors[m] if m in (V2,V3) else blend(p.bg,p.colors[m],.88)
            points=[(x(n),y(v)) for n,v in series[m]]
            require(all(x0+52<=u<=x0+524 and y0+22<=v<=y0+159 for u,v in points),"Log plot extent")
            w=2.7 if m==V3 else 2.0 if m==V2 else 1.15
            p.curve(points,color,w,[3,2] if j%3==1 and j<10 else None)
            for u,v in points:
                if m in (V2,V3):p.dot(u,v,3.2,color,p.bg,.7)
                else:p.dot(u,v,1.8,p.bg,color,.95)
    p.line(44,628,1156,628)
    b=g[V3]["32768"];c=g[V3]["1048576"];f=g[V3]["10485760"]
    items=[("32,768 sites",timefmt(b["step_ms"]),f'Full step. Preparation took {timefmt(b["prep_ms"])}.'),
           ("1,048,576 sites",f'{c["step_peak_bytes"]/1.e9:.3f} GB',"Active peak during training"),
           ("10,485,760 sites",f'{f["combined_bytes"]/1.e9:.3f} GB',"Host peak plus device and cache"),
           ("End-to-end forward",timefmt(f["gross_ms"]),"10M sites with 16 mode coefficients")]
    for j,(k,v,z) in enumerate(items):p.metric(44+284*j,656,k,v,z,261,p.blue if j in (1,2) else p.ink)
    p.text(44,744,"GB uses decimal units. Each series stops at its last measured order. The 8 GB device capacity is a reference. There are no SM75 timings on this page.",11,p.mute,maxw=1110)

def annotated(p,coords,bounds):
    # Choose the closest unoccupied label position. Point identifiers match the table.
    ax,ay,bx,by=bounds
    centers=list(coords.values())
    for name in sorted(coords,key=lambda k:LINEAGE.index(k),reverse=True):
        u,v=coords[name]
        text=str(LINEAGE.index(name)+1)
        color=p.colors[name]
        face="Strong" if name in (V2,V3) else "Medium"
        candidates=[]
        for radius in (13,19,25,32,41,52,65,84,108,136):
            for degrees in (-45,45,-135,135,-90,90,0,180,-25,25,-155,155,-65,65,-115,115):
                angle=math.radians(degrees)
                a,b=u+radius*math.cos(angle),v+radius*math.sin(angle)
                box=p.extent(a,b+3.2,text,10.8,face,"c")
                if not(ax<=box[0] and ay<=box[1] and box[2]<=bx and box[3]<=by and p.free(box,3)):continue
                if any(cross(box,(q-5,r-5,q+5,r+5),1) for q,r in centers):continue
                candidates.append((a,b,box,radius))
                break
            if candidates:break
        require(candidates,"Point label placement")
        a,b,box,radius=candidates[0]
        if radius>18:
            p.line(u,v,u+(a-u)*(1.-7/radius),v+(b-v)*(1.-7/radius),blend(p.bg,color,.72),.8)
        p.rect(box[0]-1.5,box[1]-1,box[2]-box[0]+3,box[3]-box[1]+1.5,p.bg)
        p.text(a,b+3.2,text,10.8,color,face,"c")
    for name,(u,v) in coords.items():
        p.dot(u,v,4.2 if name in (V2,V3) else 3.3,p.colors[name],p.bg,.9)

def pad(ticks,amount=.04):
    lo,hi=min(ticks),max(ticks)
    return lo-amount*(hi-lo),hi+amount*(hi-lo)

def pareto(d,p):
    a=d["ranking"]["A"]["rmsd"]["values"]
    b=d["ranking"]["D"]["dist"]["values"]
    speeds={m:d["grid"][m].get("2048",{}).get("ms") for m in LINEAGE}
    for i,(name,xx,yy,note) in enumerate([
          ("Shape and distance",a,b,"A RMSD (x)   /   D error (y)"),
          ("Time and shape",speeds,a,"2,048-site forward ms (x)   /   A RMSD (y)")]):
        x0=44+i*574
        p.head(x0,154,"AB"[i],name,note,536)
        samples={m:(xx[m],yy[m]) for m in LINEAGE if xx[m] is not None and yy[m] is not None}
        xv,yv=zip(*samples.values())
        xt=(logr(xv) if i else linear(xv,5))
        yt=linear(yv,4)
        xr=(min(xt)*.82,max(xt)*1.22) if i else pad(xt)
        x,y=axes(p,(x0+53,178,468,159),xt,yt,xr,pad(yt,.09),logx=bool(i),xf=decimal,yf=decimal)
        coords={m:(x(u),y(v)) for m,(u,v) in samples.items()}
        frontier=[k for k,(u,v) in samples.items() if not any((s<u and t<=v) or (s<=u and t<v) for s,t in samples.values())]
        points=sorted(coords[k] for k in frontier)
        p.curve(points,p.teal,1.4,[4,3])
        for u,v in points:p.dot(u,v,7.3,p.bg,p.teal,1.15)
        annotated(p,coords,(x0+56,178,x0+519,334))
    p.line(44,379,1156,379)
    p.head(44,409,"C","Three-seed means","Lower is better",531)
    for x,label,align in ((45,"ID","l"),(87,"Lineage","l"),(361,"A RMSD","r"),(470,"D error","r"),(575,"ms at 2k","r")):
        p.text(x,435,label,10.8,p.mute,"Medium",align)
    for j,m in enumerate(LINEAGE):
        y=460+21*j
        if m==V3:p.rect(40,y-15,545,21,p.pale)
        p.dot(49,y-3.5,3.5,p.colors[m])
        p.text(61,y,str(j+1),11,p.colors[m],"Strong")
        face="Strong" if m in (V2,V3) else "Main"
        p.text(87,y,short(m),11.5,p.ink,face)
        for x,value in ((361,fmt(a[m],5)),(470,fmt(b[m],5)),(575,fmt(speeds[m],2))):
            p.text(x,y,value,11.5,p.blue if m==V3 else p.ink,face,"r")
    p.head(618,409,"D","Eigen-SWA checkpoints","A validation RMSD",536)
    traces=d["convergence"]["A"]
    colors=[p.blue,p.teal,p.orange]
    for j in range(3):p.key(672+j*109,439,colors[j],f"Seed {j}",103)
    p.dot(1016,435,4,p.bg,p.mute,1.2)
    p.text(1028,439,"Selected",10.8,p.mute)
    vals=[r[2] for t in traces for r in t["values"]]
    yt=linear(vals)
    x,y=axes(p,(677,465,458,161),[0,120,240,360,480,600],yt,(0,609),pad(yt,.07))
    for j,t in enumerate(traces):
        pts=[(x(r[0]),y(r[2])) for r in t["values"]]
        p.curve(pts,colors[j],1.7)
        for u,v in pts:p.dot(u,v,2,colors[j])
        p.dot(*pts[t["best"]],4.7,p.bg,colors[j],1.8)
    p.text(906,667,"Synchronized update time (s)",10.5,p.mute,"Medium","c")
    p.text(618,700,"Each circle marks the earliest best validation objective for one seed.",11.5,p.ink,maxw=537)
    sd=d["ranking"]["A"]["rmsd"]["seed_sd"]
    read=median(r["readout_ms"] for r in d["summary"]["A"])
    p.text(618,721,f"Test RMSD SD {sd:.5f} across seeds. Median checkpoint readout {read:.2f} ms.",11.5,p.mute,maxw=537)
    p.text(44,748,"ID numbers match the points. Rings mark nondominated measurements. Missing times have no plotted point.",10.7,p.mute,maxw=1110)

def triangle(p,cx,cy,flip):
    pts=[(-68,32),(-30,-41),(62,16),(18,58)]
    pts=[(cx+flip*x,cy+y) for x,y in pts]
    color=p.blue if flip==1 else p.orange
    for face,ratio in [((0,1,2),.12),((0,2,3),.23),((1,2,3),.12)]:
        p.polygon([pts[i] for i in face],blend(p.bg,color,ratio))
    for k,j in [(0,2),(1,3),(0,1),(2,3),(1,2),(0,3)]:
        p.line(*pts[k],*pts[j],color if (k,j) in ((0,1),(2,3)) else blend(p.bg,color,.7),
               3.2 if (k,j) in ((0,1),(2,3)) else 1.15,[3,3] if (k,j)==(0,2) else None)
    for i,((x,y),s) in enumerate(zip(pts,("u","u+1","v","v-1"))):
        p.dot(x,y,5.6,color,p.bg,1.3)
        sign=flip*(-1 if i<2 else 1)
        p.text(x+sign*11,y+(3,-6,3,7)[i],s,12,p.ink,"Medium","r" if sign<0 else "l")

def geometry(d,p):
    p.head(44,150,"A","Local rows and a reciprocal boundary","16 logical slots",535)
    p.head(618,150,"B","The signed two-rung volume","One paired stem",536)
    # A row diagram with six stationary anchor rows and two exchanged residuals.
    for block,left in enumerate((55,426)):
        p.text(left+70,179,"Tile t" if block==0 else "Tile t + 1",12,p.ink,"Medium","c")
        for i in range(8):
            c=p.blue if i<4 else p.teal if i<6 else p.orange
            p.rect(left,189+17*i,142,14,blend(p.bg,c,.16))
            p.rect(left,189+17*i,4,14,c)
            p.line(left+71,191+17*i,left+71,201+17*i,c,.85)
            for k in (0,1):
                p.dot(left+37+68*k,196+17*i,2.1,c)
    for y,txt,c in [(219,"8 global pivots",p.blue),(270,"4 leaf pivots",p.teal),(300,"4 residuals",p.orange)]:
        p.text(311,y,txt,11.8,c,"Strong","c")
    for x,dx in ((197,1),(426,-1)):
        for y,h,c in ((189,65,p.blue),(257,31,p.teal)):
            p.curve([(x+dx*4,y),(x+dx*11,y),(x+dx*11,y+h),(x+dx*4,y+h)],c,1.05)
    for a,b in ((298,315),(315,298)):
        p.curve([(197,a),(234,a),(284,311 if a==298 else 324),(339,324 if a==298 else 311),(385,b),(426,b)],p.orange,1.2)
    p.text(44,352,"Endpoint germs regenerate edge fields inside each tile.",12.2,p.ink,maxw=536)
    p.text(44,373,"Only two of eight packed rows need the reciprocal halo.",12.2,p.mute,maxw=536)
    triangle(p,747,238,1)
    triangle(p,1023,238,-1)
    p.line(885,180,885,308,p.rule,.8,[3,4])
    p.text(747,329,"Local orientation",11.6,p.blue,"Medium","c")
    p.text(1023,329,"Mirror image",11.6,p.orange,"Medium","c")
    p.text(618,352,"Reflection reverses the sign of the determinant.",12.2,p.ink)
    p.text(618,373,"The local test still applies when only one stem remains.",12.2,p.mute)
    p.line(44,399,1156,399)
    p.head(44,432,"C","Hits through the contact funnel","Entry counts across three seeds",535)
    p.head(618,432,"D","Four-sheet ribbon","131,072 sites",536)
    for x,s in [(328,"R1"),(499,"R1-Scratch")]:
        p.text(x,470,s,12,p.ink,"Strong","c")
        p.line(x-75,479,x+75,479,p.rule)
    p.text(45,500,"Stage",11,p.mute,"Medium")
    for j in range(4):p.text(282+j*87,500,"v2" if j%2==0 else "v3",11,p.orange if j%2==0 else p.blue,"Strong","c")
    for i,s in enumerate(STAGES):
        y=531+i*33
        p.line(44,y-21,578,y-21,p.rule,.67)
        p.text(45,y,("Candidate","Live","Recruited","Closed on sheet","Final geometry")[i],12.2,p.ink,"Medium" if i in (2,4) else "Main")
        for j in range(4):
            task=("R1","Scratch")[j//2]
            k=(V2,V3)[j%2]
            color=p.colors[k]
            g=d["funnel"][task]["entry"]
            maxv=max(g[t][s]["hits"] for t in (V2,V3))
            val=g[k][s]["hits"]
            x=282+j*87
            if val:p.rect(x-32,y-15,64*val/maxv,20,blend(p.bg,color,.15))
            p.text(x,y,f"{val:,}",12.1,p.ink,"Strong" if j%2 else "Main","c",59)
    for j,t in enumerate(("R1","Scratch")):
        m=d["contacts"][t]["group"]
        s="R1" if j==0 else "R1-Scratch"
        p.text(44,701+22*j,f'{s} grouped    {m["hits"]:,} hits from {m["calls"]:,} calls    /    uniform expectation {m["uniform_hits"]:.2f}',11.6,p.mute,maxw=535)
    p.text(44,748,"The final geometry can also contain contacts outside the selected patch.",10.7,p.mute,maxw=533)
    # Project actual coordinates and one arc per selected long chord bundle.
    points=np.array(d["ribbon_path"],float)
    points=points-points.mean(0)
    _,_,v=np.linalg.svd(points,full_matrices=False)
    points=points@v[:2].T
    lo=points.min(0);hi=points.max(0)
    scale=min(485/max(hi[0]-lo[0],1.e-6),116/max(hi[1]-lo[1],1.e-6))
    points=(points-.5*(hi+lo))*scale+[887.,516.]
    cols=[blend(p.blue,p.teal,j/15) for j in range(16)]
    edges=np.linspace(0,len(points)-1,17).astype(int)
    for j,(a,b) in enumerate(zip(edges,edges[1:])):p.curve(points[a:b+1],cols[j],.82)
    p.dot(*points[0],3.7,p.blue,p.bg,.9)
    p.dot(*points[-1],3.7,p.teal,p.bg,.9)
    p.text(886,596,"Principal-plane projection of the selected sheet",10.6,p.mute,"Main","c")
    z=d["ribbon"]["131072"]
    p.metric(618,632,"Boundary matches",f'{z["first"]+z["last"]} / 33',"18 left and 15 right pairs",172,p.blue)
    p.metric(804,632,"Fold time",timefmt(z["ms"]),"Median of three folds",157)
    p.metric(986,632,"Active peak",f'{z["peak_bytes"]/1.e9:.3f} GB',"Decimal units",165)
    t=d["ribbon"]["32768"]
    p.text(618,724,f'The 32,768-site fold took {timefmt(t["ms"])}. All four sheets entered the energy test.',11.4,p.ink,maxw=533)
    p.text(618,747,"The trace samples sites in contour order. Boundary counts use every site.",10.7,p.mute,maxw=534)

def silicon(d,p):
    p.head(44,150,"A","Public 3D geometry","Proper RMSD and bond MAE in Å",556)
    p.head(639,150,"B","Local numerical parity","Worst value in ppm",517)
    fields=[("R1","rmsd","R1"),("Scratch","rmsd","R1-Scratch"),("R2","rmsd","R2"),("R2","bond","R2 bond")]
    p.text(45,188,"Lineage",11,p.mute,"Medium")
    for j,(t,k,title) in enumerate(fields):p.text(273+j*108,188,title,11,p.mute,"Medium","r")
    for i,m in enumerate(PUBLIC):
        y=218+25*i
        p.line(44,y-17,600,y-17,p.rule,.65)
        if m==V3:p.rect(42,y-16.5,564,23.5,p.pale)
        p.dot(50,y-4,3.8,p.colors[m])
        p.text(65,y,short(m),12,p.ink,"Strong" if m==V3 else "Main")
        for j,(t,k,_) in enumerate(fields):
            val=d["ranking"][t][k]["values"][m]
            p.text(273+j*108,y,fmt(val,5 if k=="bond" else 4),12,p.blue if m==V3 else p.ink,"Strong" if m==V3 else "Main","r")
    r=[100*d["ranking"][t]["reflected"]["values"][V3] for t in ("R1","Scratch")]
    p.text(44,404,f"Reflected fits    R1 {r[0]:.2f}%     /     R1-Scratch {r[1]:.2f}%",11.8,p.mute,"Medium")
    pairs=(("metal","mlx"),("metal","cpu"),("mlx","cpu"))
    for j,t in enumerate(("Initialized","After 160 updates")):
        x=844+210*j
        p.text(x,182,t,11,p.ink,"Medium","c")
        p.line(x-99,189,x+99,189,p.rule)
    for j in range(6):
        p.text(778+68.2*j,208,("M / L","M / T","L / T")[j%3],10,p.mute,"Medium","c")
    for i,task in enumerate(("A","D","R1","Scratch","R2")):
        y=234+29*i
        p.text(639,y,task if task!="Scratch" else "R1-Scratch",11.7,p.ink,"Medium")
        for j in range(6):
            mode=("initial","fitted")[j//3]
            a,b=pairs[j%3]
            mat=d["parity"][mode][task]
            value=max(mat[k][f] for f in ("gradient","output") for k in (a+"/"+b,b+"/"+a))*1.e6
            center=778+68.2*j
            col=p.blue if value<10 else p.orange
            p.rect(center-32,y-17,64,26,blend(p.bg,col,.09+.35*min(1,value/10)))
            p.text(center,y,f"{value:.2f}",11.6,p.ink,"Medium","c")
    p.text(639,382,"M  Metal      L  MLX CPU      T  PyTorch CPU",11.6,p.mute,"Medium")
    p.text(639,404,"Both directions, outputs and gradients. The limit is 10 ppm.",11,p.mute)
    p.line(44,426,1156,426)
    p.head(44,460,"C","Measured work intervals at 1,048,576 sites","Fraction of forward wall time",661)
    s=d["timings"]["1048576"]["forward"];h=d["heterogeneous"]["1048576"]
    p.key(45,490,p.blue,"GPU + CPU",144)
    p.key(227,490,p.teal,"GPU + CPU + Core ML",221)
    for i,(tag,key) in enumerate([("Metal command buffers","gpu_seconds"),("CPU buckets and spectra","cpu_seconds"),
             ("Core ML lift","lift_seconds"),("Metal and CPU overlap","concurrent_seconds"),
             ("Metal and Core ML overlap","lift_overlap_seconds"),("All three intervals","triple_overlap_seconds")]):
        y=524+30*i
        p.text(44,y,tag,11.8,p.ink,"Medium",maxw=172)
        for j,b in enumerate((s,h)):
            rate=b[key]*1000/b["forward_ms"]
            c=p.blue if j==0 else p.teal
            p.rect(225,y-12+j*9,348,6,blend(p.bg,p.rule,.50))
            if rate>0:p.rect(225,y-12+j*9,348*min(1,rate),6,c)
            p.text(636+68*j,y,f"{rate*100:.2f}%" if (i not in (2,4,5) or j) else "-",10.8,c,"Medium","r",60)
    p.head(749,460,"D","End-to-end forward","Median of three",404)
    for x,s0,a in [(750,"Sites","l"),(993,"Two engines","r"),(1155,"Opt-in lift","r")]:
        p.text(x,498,s0,11,p.mute,"Medium",a)
    for i,n in enumerate(("32768","1048576","10485760")):
        y=533+i*39
        p.line(750,y-23,1155,y-23,p.rule,.7)
        p.text(750,y,f"{int(n):,}",12.8,p.ink,"Medium")
        for j,s0 in enumerate([d["timings"][n]["forward"],d["heterogeneous"][n]]):
            p.text(993+162*j,y,timefmt(s0["gross_ms"]),13,p.blue if not j else p.teal,"Strong","r")
    p.text(750,650,"FP16 products use FP32 accumulators. BF16 is auxiliary.",11.4,p.mute,maxw=405)
    preferred="Neural Engine" if h["preferred_neural"] else "CPU or undetermined"
    p.text(750,672,f"Core ML preferred device    {preferred}",11.6,p.ink,"Medium",maxw=405)
    p.line(44,701,1156,701,p.rule,.7)
    p.text(44,726,"The bars show timed intervals and their intersections. Overlap allows concurrent work. These are elapsed times, with no inference about hardware occupancy.",11.3,p.mute,maxw=1110)
    p.text(44,747,"End-to-end time includes input generation. The optional pointwise lift is excluded from fitting and the parity grid.",11.3,p.mute,maxw=1110)

def render(d,folder,proof=False):
    sizes=d["grid"][V3]
    top=sizes["10485760"]
    titles=[
        ("Scaling to 10,485,760 sites",
         f'The largest forward pass took {timefmt(top["gross_ms"])} with preparation. Training reached 1,048,576 sites with two reusable 4,096-row tiles.'),
        ("Shape error, distance error and speed",
         "Thirteen architectures share the two reference tasks. Each point uses the measured seed mean and the available local timing."),
        ("Which contacts survive the fold?",
         "The same endpoint data determine each local edge. Signed tetrahedra distinguish mirror images before four sheets compete on energy."),
        ("Public geometry and local arithmetic",
         "Three seeds per benchmark. The parity grid compares initialized and fitted weights. The lower panels time the optional pointwise lift.")]
    metadata=[]
    for i,(title,subtitle) in enumerate(titles):
        for dark in (True,False):
            p=Page(i+1,dark,folder,title,subtitle,proof)
            (scaling,pareto,geometry,silicon)[i](d,p)
            metadata.append(p.save())
    return dict(author=AUTHOR,records=metadata)
