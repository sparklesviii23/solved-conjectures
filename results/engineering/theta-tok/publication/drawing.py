# (c) 2026 Vlad-Andrei Pomirleanu
"""Geometric drawing primitives for the four measurement plates."""
import math
import os
from pathlib import Path
import struct
import subprocess
import sys
import zlib
import re
from common import ROOT, OUT, AUTHOR, read, record, digest, reserve
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from PIL import Image

W,H=936,672
M=46
RIGHT=W-M
FOLDER=ROOT/"output/pdf"
TEMP=ROOT/"tmp/pdfs"
FILE="/System/Library/Fonts/HelveticaNeue.ttc"
for alias,idx in (("N",0),("B",1),("M",10)):
    pdfmetrics.registerFont(TTFont(alias,FILE,subfontIndex=idx))

COLOR={
    "paper":("#FFFFFF","#141618"), "ink":("#162328","#F2F4F4"),
    "tone":("#41535B","#C2CCCF"), "soft":("#556870","#A7B5BC"),
    "rule":("#D5DFE1","#3D454A"), "quiet":("#F0F5F5","#20292C"),
    "accent":("#006F68","#55DCC4"), "teal":("#008775","#62D6C1"),
    "pale":("#D9F0EA","#183D39"), "purple":("#7257A7","#BAA2ED"),
    "black":("#24373E","#DFE5E5"),"blue":("#3162AB","#8DB7FF"),
    "orange":("#AC4B28","#FF9869"), "sand":("#F9EADF","#4A2D23"),
    "ochre":("#8A660B","#EFC45B"),"muted":("#70888E","#8B9DA1"),
    "steel":("#496777","#95B8CA"),"faint":("#E9EEF0","#2D3438"),
}
def blend(p,q,alpha):
    a=tuple(int(p[i:i+2],16) for i in (1,3,5))
    b=tuple(int(q[i:i+2],16) for i in (1,3,5))
    return "#"+"".join(f"{round(u*(1-alpha)+v*alpha):02x}" for u,v in zip(a,b))

class Plate:
    def __init__(self,index,section,title,subtitle,dark):
        self.dark=dark
        self.i=index
        self.palette={key:value[int(dark)] for key,value in COLOR.items()}
        self.labels=[]
        self.collisions=[]
        self.artist=[]
        self.name=f"plate_{index}_"+("dark" if dark else "light")
        self.base=(TEMP if dark else FOLDER)/self.name
        self.base.parent.mkdir(parents=True,exist_ok=True)
        self.pdf=self.base.with_suffix(".pdf")
        self.c=canvas.Canvas(str(self.pdf),pagesize=(W,H),pageCompression=1,
                             invariant=True,initialFontName="N",initialFontSize=10)
        self.c.setAuthor(AUTHOR)
        self.c.setCreator(AUTHOR)
        self.c.setTitle(f"Θ-Tok   /   {title}")
        self.c.setSubject("Reversible multiscale representation and measured numerical behavior")
        self.c._doc.info.producer=AUTHOR
        self.rect(0,0,W,H,"paper")
        self.rect(M,27,16,3.8,"accent")
        self.text(M+23,32,f"Θ-TOK     /     {section.upper()}",9.2,"B","accent")
        self.text(RIGHT,32,f"PLATE   0{index}    /    04",9.2,"B","soft","r")
        self.text(M,72,title,28.5,"B","ink")
        self.text(M,96,subtitle,12.25,"N","tone")
        self.line(M,115,RIGHT,115,"rule",.9)
        self.line(M,H-49,RIGHT,H-49,"rule",.8)
        self.text(M,H-25,AUTHOR,9.1,"M","tone")
        self.text(RIGHT,H-25,"Θ-Tok     /     Apple M4 Pro     /     2026",9.1,"N","soft","r")

    def color(self,key):
        return HexColor(self.palette.get(key,key))

    def rect(self,x,y,w,h,fill):
        self.c.setFillColor(self.color(fill))
        self.c.rect(x,H-y-h,w,h,fill=1,stroke=0)

    def line(self,x,y,u,v,ink="rule",width=.75,dash=None):
        self.c.setStrokeColor(self.color(ink));self.c.setLineWidth(width)
        self.c.setDash(dash or [])
        self.c.line(x,H-y,u,H-v)

    def poly(self,pts,ink,width=1.,fill=None,dash=None):
        if not pts:
            return
        self.c.setStrokeColor(self.color(ink))
        self.c.setLineWidth(width)
        self.c.setLineJoin(1)
        self.c.setDash(dash or [])
        path=self.c.beginPath()
        path.moveTo(pts[0][0],H-pts[0][1])
        for x,y in pts[1:]:
            path.lineTo(x,H-y)
        if fill:
            path.close()
            self.c.setFillColor(self.color(fill))
        self.c.drawPath(path,stroke=int(width>0),fill=int(bool(fill)))

    def dot(self,x,y,r,fill="ink",edge=None,weight=.7):
        self.c.setFillColor(self.color(fill))
        if edge:
            self.c.setStrokeColor(self.color(edge))
            self.c.setLineWidth(weight)
            self.c.setDash([])
        self.c.circle(x,H-y,r,stroke=int(bool(edge)),fill=1)

    def text(self,x,y,msg,sz=10.,face="N",ink="ink",align="l",maxw=None):
        msg=str(msg)
        width=pdfmetrics.stringWidth(msg,face,sz)
        if maxw and width>maxw:
            raise ValueError(f"{self.name} label too wide {msg} {width:.2f} > {maxw:.2f}")
        font=pdfmetrics.getFont(face).face
        missing=[s for s in msg if ord(s) not in font.charWidths]
        if missing:
            raise ValueError(("Glyph",missing))
        left=x-{"l":0,"c":width*.5,"r":width}[align]
        top=y-.80*sz
        bottom=y+.215*sz
        right=left+width
        if left<0 or top<0 or right>W or bottom>H:
            raise ValueError(("Bounds",msg,(left,top,right,bottom)))
        if not msg.strip():
            return
        for a,b,c,d,other in self.labels:
            if min(right,c)-max(left,a)>.1 and min(bottom,d)-max(top,b)>.1:
                self.collisions.append((msg,other))
        self.labels.append((left,top,right,bottom,msg))
        self.c.setFillColor(self.color(ink))
        self.c.setFont(face,sz)
        self.c.drawString(left,H-y,msg)
        return width

    def head(self,x,y,letter,title):
        self.text(x,y,letter,11,"B","accent")
        self.text(x+20,y,title,13.4,"B","ink")

    def note(self,x,y,lines,sz=9.6,ink="soft",gap=14,maxw=None):
        for j,t in enumerate(lines):
            self.text(x,y+j*gap,t,sz,"N",ink,maxw=maxw)

    def arrow(self,x,y,u,v,ink="tone",w=1.1):
        angle=math.atan2(v-y,u-x)
        a,b=math.cos(angle),math.sin(angle)
        self.line(x,y,u-2*a,v-2*b,ink,w)
        self.poly([(u,v),(u-5*a+2.25*b,v-5*b-2.25*a),
                   (u-5*a-2.25*b,v-5*b+2.25*a)],ink,0,ink)

    def table(self,x,y,right,headers,rows,cols,step=22,hot=(),note=(),font=10.4):
        positions=[x]+cols
        for j,(xx,s) in enumerate(zip(positions,headers)):
            self.text(xx,y,s,9.2,"M","soft","l" if not j else "r")
        self.line(x,y+7,right,y+7,"rule",.75)
        for i,row in enumerate(rows):
            top=y+7+i*step
            if i in hot:
                self.rect(x-4,top+.5,right-x+8,step-1,"pale")
            base=top+step/2+font*.33
            for j,(xx,s) in enumerate(zip(positions,row)):
                face="B" if i in hot else ("M" if j==0 else "N")
                ink="accent" if i in hot else "orange" if i in note else "ink"
                self.text(xx,base,s,font,face,ink,"l" if j==0 else "r")
            if i not in hot:
                self.line(x,top+step,right,top+step,"faint",.55)
        return y+7+len(rows)*step

    def save(self):
        if self.collisions:
            raise ValueError((self.i,self.collisions[:15]))
        self.c.showPage()
        self.c.save()
        return dict(text_runs=len(self.labels),collisions=len(self.collisions),page=[W,H])

def png_chunk(kind,data):
    return struct.pack(">I",len(data))+kind+data+struct.pack(">I",zlib.crc32(kind+data))

def render(plate):
    reserve(90<<20)
    TEMP.mkdir(exist_ok=True,parents=True)
    file=FOLDER/(plate.name+".png")
    source=plate.pdf
    txt=subprocess.check_output(["pdftotext","-layout",str(source),"-"]).decode()
    if "Θ-Tok" not in txt or AUTHOR not in txt:
        raise ValueError("Text coverage")
    fonts=subprocess.check_output(["pdffonts",str(source)],text=True).splitlines()[2:]
    if not fonts or not all("HelveticaNeue" in t and "TrueType" in t and t.split()[-5:-2]==["yes","yes","yes"] for t in fonts):
        raise ValueError(("Embedding",fonts))
    images=subprocess.check_output(["pdfimages","-list",str(source)],text=True).splitlines()[2:]
    if images:
        raise ValueError("Bitmap in drawing")
    subprocess.run(["pdftoppm","-r","300","-png","-singlefile",str(source),str(TEMP/plate.name)],check=True)
    raw=(TEMP/(plate.name+".png")).read_bytes()
    chunks=[raw[:8]]
    p=8
    while p<len(raw):
        n,k=struct.unpack_from(">I4s",raw,p)
        if k not in (b"pHYs",b"tEXt",b"iTXt",b"tIME"):
            chunks.append(raw[p:p+12+n])
        if k==b"IHDR":
            chunks+=[png_chunk(b"pHYs",struct.pack(">IIB",11811,11811,1)),
                     png_chunk(b"tEXt",b"Author\0"+AUTHOR.encode())]
        p+=n+12
    file.write_bytes(b"".join(chunks))
    with Image.open(file) as img:
        assert img.size==(3900,2800)
        assert img.getpixel((0,0))==((20,22,24) if plate.dark else (255,255,255))
        assert round(img.info["dpi"][0])==300
    subprocess.run(["pdftoppm","-r","111","-png","-singlefile",str(source),
                    str(TEMP/(plate.name+"_review"))],check=True)
    return dict(pixels=[3900,2800],fonts_embedded=True,vector=True,images=0,
                font_count=len(fonts),sha256=digest(source),png=digest(file))
