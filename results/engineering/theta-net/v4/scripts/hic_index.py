# (c) 2026 Vlad-Andrei Pomirleanu
"""Juicer version seven. Index operations only, independent of edge contents."""
import struct
from pathlib import Path
import numpy as np
from limits import CREDIT
class Reader:
    def __init__(self,b,i=0):self.b=b;self.i=i
    def read(self,t):
        x=struct.unpack_from('<'+t,self.b,self.i)
        self.i+=struct.calcsize('<'+t)
        return x[0] if len(x)==1 else x
    def text(self):
        j=self.b.index(b'\x00',self.i)
        s=self.b[self.i:j].decode("utf-8")
        self.i=j+1
        return s
    def words(self):
        n=self.read('i');v=np.frombuffer(self.b,'<i4',n,self.i)
        self.i+=4*n;return v
def header(b):
    h=Reader(b)
    if h.text()!='HIC' or h.read('i')!=7:raise ValueError("Matrix format")
    jump=h.read('q')
    if h.text()!='hg19':raise ValueError('Contact assembly')
    for _ in range(h.read('i')*2):h.text()
    chrom=[(h.text(),h.read('i')) for j in range(h.read('i'))]
    bp=h.words();fg=h.words()
    if fg[-1]!=1 or bp[-1]!=5000:raise ValueError('Fragment and physical resolutions')
    cuts=[h.words() for j in chrom]
    if h.i>len(b):raise ValueError('Truncated header')
    return jump,chrom,cuts
def directory(b):
    r=Reader(b,4)
    d={}
    for _ in range(r.read('i')):
        k=r.text()
        d[k]=r.read('qi')
    return d
def zoom(b,want):
    r=Reader(b)
    a,c,n=r.read('iii')
    for k in range(n):
        unit=r.text()
        idx,total,_,_,_,width,dim,cols,blocks=r.read('iffffiiii')
        if (unit,width)==want:
            m=np.frombuffer(b,dtype=[('id','<i4'),('pos','<i8'),('size','<i4')],count=blocks,offset=r.i)
            m=m[m['pos'].argsort()]
            if len(m)==0 or not np.all(m['pos'][1:]==m['pos'][:-1]+m['size'][:-1]):raise ValueError("Block packing")
            return a,c,dim,cols,m
        r.i+=blocks*16
    raise KeyError(want)
def include(a,c,m,cols):
    if a!=c:return np.ones(len(m),bool)
    ids=m['id'].astype('int64')
    delta=abs(ids//cols-ids%cols)
    h=(ids*1103515245+12345+a*73229)&0x7fffffff
    if a==2:return np.ones(len(m),bool)
    return (delta<1)|(h%8==0)
def pairs():
    return [(j,j) for j in range(1,24)]+[(j,j+1) for j in range(1,23)]+[(1,23)]
def plan(p):
    for a,c in pairs():
        key=f'{a}_{c}'
        want=('FRAG',1) if a==c else ('BP',250000)
        aa,cc,dim,cols,m=zoom((p/(key+'.zidx')).read_bytes(),want)
        assert (aa,cc)==(a,c)
        keep=include(a,c,m,cols)
        yield key,want,dim,cols,m,keep
