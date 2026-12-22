# (c) 2026 Vlad-Andrei Pomirleanu
"""Vector plotting in points with identical geometry in the two palettes."""
from pathlib import Path
import math,io,subprocess,tempfile,os
from statistics import median,mean
import numpy as np
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from PIL import Image,PngImagePlugin
from limits import CREDIT,ROOT,space
from seal import ensure,read,sha,write,require_test,QUAL
from publication import FIGURES,pdf_check,image_check
from v3.geometry import MAIN,WIDE,BF,DET,DIRECT,TWO
from evaluate import DENSE,MIX,VECTOR,PRIOR_WIDE
from contract import SECOND
FNO,ATTN,S16,S32='Point-FNO-3D','GeoLinAttn','SchurOp-16','SchurOp-32'
OLD,PRIOR,OLD_BF,OLD_DET,GLOBAL,RANDOM=SECOND
import re
from audit import SCAN
from functools import lru_cache

W,H=1248,886
LEFT,RIGHT=48,1200
INNER=RIGHT-LEFT
FONT="/System/Library/Fonts/HelveticaNeue.ttc"
for name,idx in (("Main",0),("Strong",1),("Medium",10)):
    pdfmetrics.registerFont(TTFont(name,FONT,subfontIndex=idx))
DISPLAY=(DENSE,MIX,FNO,VECTOR,ATTN,S16,S32,OLD,PRIOR,OLD_BF,OLD_DET,GLOBAL,RANDOM,MAIN,WIDE,BF,DET,DIRECT,TWO)
LIGHT=('#B94068','#BC5727','#09816D','#8654AD','#906B19','#7E8390','#54657B','#9A6E48','#D06727',
       '#908057','#99693B','#AE4162','#886E46','#005FCE','#008373','#B32D88','#5B7D18','#B02D3C','#604CC6')
DARK=('#FC86A7','#FF9D60','#6DD9B6','#C4A0FC','#E9CC74','#9DA6B3','#BBC9D2','#CE9564','#FFAE70',
      '#D9A764','#D9C584','#FF82A5','#D5C9A6','#72AFFF','#42D5C1','#F189DC','#BBDA6A','#FF7A72','#A69AFF')
SHAPES=('circle','square','triangle','diamond','cross','disc','ring','disc','square','square','triangle',
        'cross','ring','circle','diamond','square','triangle','cross','ring')
ILLUSTRATIONS=ROOT/'presentation/plates'
BAD=SCAN
def blend(a,b,t):
    t=min(1.,max(0.,t))
    return '#'+''.join(f'{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}' for i in (1,3,5))
def ramp(palette,t):
    t=max(0.,min(t,1.))*(len(palette)-1)
    i=min(int(t),len(palette)-2)
    return blend(palette[i],palette[i+1],t-i)
def num(x,prec=3):
    return '—' if x is None else f'{x:,.{prec}f}'
def ms(x):
    if x is None:return '—'
    return num(x,2 if x<10 else 1 if x<100 else 0)
def compact(x):
    if x>=1.e6:return f'{x/1e6:.2f}M'
    return f'{x:,.0f}'
def scale(lo,hi,start,end,log=False):
    a=math.log if log else float
    left=a(lo);width=a(hi)-left
    ensure(width>0,'Axis span')
    return lambda v:start+(a(v)-left)*(end-start)/width
def overlap(a,b,pad=.5):
    return a[0]<b[2]+pad and b[0]<a[2]+pad and a[1]<b[3]+pad and b[1]<a[3]+pad
def text_width(s,size=11,font='Main'):
    return pdfmetrics.stringWidth(str(s),font,size)
def rectangle(x,y,s,size=11,font='Main',align='l'):
    w=text_width(s,size,font)
    x0=x-w*{'l':0.,'r':1.,'c':.5}[align]
    return (x0,y-.845*size,x0+w,y+.25*size)

class Page:
    def __init__(self,index,dark,title,subtitle,folder=ILLUSTRATIONS):
        self.dark=dark;self.index=index;self.title=title;self.folder=folder
        self.bg,self.ink,self.mute,self.rule,self.subtle=(
            ('#141618','#F5F6F8','#B1BCC7','#45505A','#273038') if dark else
            ('#FFFFFF','#17202D','#526071','#D4DAE3','#EDF1F5'))
        self.color=dict(zip(DISPLAY,DARK if dark else LIGHT,strict=True))
        self.blue=self.color[MAIN];self.teal=self.color[FNO];self.warm=self.color[MIX]
        self.plum=self.color[VECTOR]
        self.neutral='#A3AEBD' if dark else '#707D91'
        self.soft=blend(self.bg,self.blue,.11 if dark else .075)
        self.buf=io.BytesIO()
        self.c=Canvas(self.buf,pagesize=(W,H),pageCompression=1,initialFontName='Main',invariant=1)
        self.c.setAuthor(CREDIT);self.c.setCreator(CREDIT);self.c.setProducer(CREDIT)
        self.c.setTitle(title+' / '+CREDIT);self.c.setSubject('Multi-level Schur energy operator / '+CREDIT)
        self.c.setKeywords(CREDIT)
        self.c.setLineCap(1);self.c.setLineJoin(1)
        self.boxes=[];self.smallest=100.
        self.rect(0,0,W,H,self.bg)
        self.name=FIGURES[index-1]+('_dark' if dark else '_light')
        # The small block diagram identifies the series on each page.
        for j in range(3):
            for k in range(3):
                if j==k or j+k==1 or j+k==3:
                    self.rect(LEFT+6*j,19+6*k,4.6,4.6,self.blue if j==k else blend(self.blue,self.bg,.55))
        self.text(75,32,'SCHUR OPERATOR    /    V3',10.8,self.ink,'Strong')
        self.text(260,32,('N2    /    ACCURACY','N2    /    ABLATIONS','N2    /    COMPUTATION','N2    /    FIELD MAPS')[index-1],
                  10.5,self.blue,'Strong')
        self.text(RIGHT,32,f'PLATE    {index:02d}    /    04',10.5,self.mute,'Medium','r')
        self.line(LEFT,48,RIGHT,48,self.rule,.9)
        self.text(LEFT,87,title,32,self.ink,'Strong',maxw=INNER)
        self.text(LEFT,114,subtitle,14.4,self.mute,maxw=INNER)
        self.line(LEFT,841,RIGHT,841,self.rule,.9)
        self.text(LEFT,865,('N2    /    750,657 trainable scalars per model    /    Three seeds','N2    /    Paired checkpoints    /    Identical examples and update budgets',
                     'Apple M4 Pro    /    24 GB unified memory    /    Synchronized calls','N2    /    Seed 13    /    Raw predictions in the original site order')[index-1],
                  10.2,self.mute,'Medium')
        self.text(RIGHT,865,CREDIT,10.2,self.mute,'Main','r')

    def free(self,box,pad=.5):
        return min(box[:2])>=0 and box[2]<=W and box[3]<=H and not any(overlap(box,b,pad) for _,b in self.boxes)
    def text(self,x,y,s,size=11,color=None,font='Main',align='l',maxw=None):
        s=str(s)
        ensure(not BAD.search(s),'Text boundary')
        if maxw:size=min(size,maxw/max(.0001,text_width(s,1.,font)))
        ensure(size>=8.25,'Text too small '+s)
        box=rectangle(x,y,s,size,font,align)
        if not self.free(box):
            conflict=[k for k,b in self.boxes if overlap(box,b)]
            raise ValueError(f'Overlap on {self.index} at {box} between {s!r} and {conflict}')
        self.boxes.append((s,box));self.smallest=min(self.smallest,size)
        face=pdfmetrics.getFont(font).face
        missing=[z for z in s if ord(z) not in face.charToGlyph]
        ensure(not missing,'Missing glyph '+str(missing))
        self.c.setFillColor(HexColor(color or self.ink));self.c.setFont(font,size)
        self.c.drawString(box[0],H-y,s)
        return box
    def rect(self,x,y,w,h,fill):
        self.c.setFillColor(HexColor(fill));self.c.rect(x,H-y-h,w,h,stroke=0,fill=1)
    def line(self,x,y,u,v,col=None,width=1,dash=None):
        self.c.setStrokeColor(HexColor(col or self.rule));self.c.setLineWidth(width)
        self.c.setDash(dash or []);self.c.line(x,H-y,u,H-v);self.c.setDash([])
    def dot(self,x,y,r,col,stroke=None,width=1):
        self.c.setFillColor(HexColor(col))
        if stroke:self.c.setStrokeColor(HexColor(stroke));self.c.setLineWidth(width)
        self.c.circle(x,H-y,r,fill=1,stroke=int(bool(stroke)))
    def curve(self,pts,col,width=1.5,dash=None):
        if len(pts)<2:return
        self.c.setStrokeColor(HexColor(col));self.c.setLineWidth(width);self.c.setDash(dash or [])
        path=self.c.beginPath();path.moveTo(pts[0][0],H-pts[0][1])
        for x,y in pts[1:]:path.lineTo(x,H-y)
        self.c.drawPath(path);self.c.setDash([])
    def polygon(self,pts,col,stroke=None,width=1):
        self.c.setFillColor(HexColor(col))
        if stroke:self.c.setStrokeColor(HexColor(stroke));self.c.setLineWidth(width)
        path=self.c.beginPath();path.moveTo(pts[0][0],H-pts[0][1])
        for x,y in pts[1:]:path.lineTo(x,H-y)
        path.close();self.c.drawPath(path,fill=1,stroke=int(bool(stroke)))
    def mark(self,x,y,name,r=4.2,col=None):
        color=col or self.color[name];style=SHAPES[DISPLAY.index(name)]
        if style=='disc':
            self.dot(x,y,r+1,color,self.bg,.95)
            self.dot(x,y,1.4,self.bg);return
        if style=='circle':self.dot(x,y,r,color,self.bg,.8);return
        if style=='ring':self.dot(x,y,r-.35,self.bg,color,1.85);return
        if style=='cross':
            for s in (-1,1):
                self.line(x-r,y-r*s,x+r,y+r*s,self.bg,3.3)
            for s in (-1,1):self.line(x-r,y-r*s,x+r,y+r*s,color,2.1)
            return
        if style=='triangle':pts=[(x,y-1.24*r),(x-1.16*r,y+.9*r),(x+1.16*r,y+.9*r)]
        elif style=='diamond':pts=[(x-r*1.25,y),(x,y-r*1.25),(x+r*1.25,y),(x,y+r*1.25)]
        else:
            t=.9*r;pts=[(x-t,y-t),(x+t,y-t),(x+t,y+t),(x-t,y+t)]
        self.polygon(pts,color,self.bg,.8)
    def heading(self,x,y,letter,label,width=500,note=''):
        self.text(x,y,letter,15.4,self.blue,'Strong')
        self.text(x+24,y,label,15.4,self.ink,'Strong',maxw=width-29-(text_width(note,10.4)+14 if note else 0))
        if note:self.text(x+width,y,note,10.4,self.mute,'Main','r')
    def key(self,y,labels=DISPLAY,left=LEFT,right=RIGHT):
        step=(right-left)/len(labels)
        for i,k in enumerate(labels):
            x=left+(i+.5)*step-.5*(text_width(k,12,'Medium')+20)
            self.mark(x+6,y-4,k,4.7);self.text(x+20,y,k,12,self.ink,'Medium')
    def label(self,x,y,text,opts,marks,limits,size=10,col=None):
        for dx,dy,align in opts:
            bx=rectangle(x+dx,y+dy,text,size,'Medium',align)
            if (self.free(bx,1.5) and bx[0]>=limits[0] and bx[1]>=limits[1] and bx[2]<=limits[2] and bx[3]<=limits[3]
                    and not any(overlap(bx,other,1.) for other in marks)):
                self.text(x+dx,y+dy,text,size,col or self.ink,'Medium',align);return True
        return False

    def save(self):
        space(32000000)
        self.c.showPage();self.c.save()
        self.folder.mkdir(exist_ok=True,parents=True)
        pdf=self.buf.getvalue()
        path=self.folder/(self.name+'.pdf');path.write_bytes(pdf)
        pdf_check(path)
        key=sha(path)
        with tempfile.TemporaryDirectory(dir=ROOT/'.work/tmp') as tmp:
            stem=Path(tmp)/'page'
            subprocess.run(['/opt/homebrew/bin/pdftoppm','-singlefile','-r','300','-png','-',str(stem)],input=pdf,check=True)
            meta=PngImagePlugin.PngInfo()
            for k in ('Author','Copyright','Creator'):meta.add_text(k,CREDIT)
            meta.add_text('Title',self.title+' / '+CREDIT)
            path=self.folder/(self.name+'.png')
            with Image.open(stem.with_suffix('.png')) as im:
                im.save(path,'PNG',pnginfo=meta,dpi=(300,300))
            image_check(path)
        print('Rendered',self.name,len(self.boxes),'labels',len(pdf),'vector bytes',flush=True)
        return dict(author=CREDIT,name=self.name,labels=len(self.boxes),overlaps=0,
                    minimum_font=float(self.smallest),vector_bytes=len(pdf),dpi=300,pdf=key,png=sha(path),
                    label_geometry=sha_boxes(self.boxes))
def sha_boxes(boxes):
    from seal import digest
    return digest([(s,[float(v) for v in b]) for s,b in boxes])
