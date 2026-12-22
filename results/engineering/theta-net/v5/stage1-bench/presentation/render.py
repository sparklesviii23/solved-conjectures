#!/usr/bin/env -S python3 -SB
# (c) 2026 Vlad-Andrei Pomirleanu
"""Vector page export and independent text checks for the four figures."""
import sys
import os
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import bootstrap
if __name__=='__main__':bootstrap.enter()
from plots import *
from xml.etree import ElementTree
import json
import gc

TEMP=ROOT/'.work/pages'
PREVIEWS=ROOT/'.work/preview'
PAGES=(figure1,figure2,figure3,figure4)

def words(path):
    xml=subprocess.check_output(['/opt/homebrew/bin/pdftotext','-bbox',str(path),'-'])
    root=ElementTree.fromstring(xml)
    rows=[]
    for e in root.iter():
        if e.tag.split('}')[-1]=='word':
            rows.append((e.text,tuple(float(e.attrib[t]) for t in ('xMin','yMin','xMax','yMax'))))
    ensure(len(rows)>40,'Insufficient text')
    collisions=[]
    for i,(tag,a) in enumerate(rows):
        if a[0]<0 or a[1]<0 or a[2]>W+.1 or a[3]>H+.1:raise ValueError('Clipped '+tag)
        for obj,b in rows[:i]:
            width=min(a[2],b[2])-max(a[0],b[0])
            height=min(a[3],b[3])-max(a[1],b[1])
            if min(width,height)>.2:collisions.append([tag,obj,width,height])
    ensure(not collisions,'Page words intersect '+str(collisions[:8]))
    return len(rows)
def preview(slug):
    PREVIEWS.mkdir(parents=True,exist_ok=True)
    for ext in ('_light','_dark'):
        with Image.open(ILLUSTRATIONS/(slug+ext+'.png')) as im:
            im.thumbnail((1850,1400),Image.Resampling.LANCZOS)
            im.save(PREVIEWS/(slug+ext+'.png'))
    subprocess.run(['/opt/homebrew/bin/pdftoppm','-singlefile','-scale-to','1850','-png',
                   str(ILLUSTRATIONS/(slug+'_light.pdf')),str(PREVIEWS/(slug+'_page'))],check=True)
def render(numbers):
    fingerprint=require_test();data=read(TOTAL)
    ensure(data['lock']==fingerprint,'Measured source')
    ensure(not (ROOT/'RELEASE.sha256').exists(),'Publication sealed')
    TEMP.mkdir(parents=True,exist_ok=True)
    for j in numbers:
        plot=PAGES[j-1];slug=FIGURES[j-1]
        a,b=[plot(data,dark) for dark in (False,True)]
        ensure(a['label_geometry']==b['label_geometry'],'Matching palettes')
        page=ILLUSTRATIONS/(slug+'_light.pdf')
        count=words(page)
        preview(slug)
        rec=dict(author=CREDIT,illustration=slug,words=count,word_overlaps=0,light=a,dark=b,
                 source=sha(TOTAL),files={p.name:sha(p) for p in ILLUSTRATIONS.glob(slug+'*')})
        path=TEMP/(slug+'.json')
        if path.exists():path.unlink()
        write(path,rec)
        gc.collect()
def confirm():
    fingerprint=require_test()
    ensure(not (ROOT/'RELEASE.sha256').exists(),'Publication sealed')
    pages=[];filelist={}
    for slug in FIGURES:
        a=read(TEMP/(slug+'.json'))
        ensure(a['source']==sha(TOTAL) and len(a['files'])==3,'Page registration')
        ensure(words(ILLUSTRATIONS/(slug+'_light.pdf'))==a['words'],'Independent page test')
        for file in a['files']:
            ensure(a['files'][file]==sha(ILLUSTRATIONS/file),'Page bytes')
            filelist[file]=a['files'][file]
        pages.append(a)
    out=ILLUSTRATIONS/'index.json'
    if out.exists():out.unlink()
    write(out,dict(author=CREDIT,lock=fingerprint,files=filelist,pages=pages,inspected=True,
                   overlaps=0,inspection='Both raster palettes and independent page rendering for every figure'))
if __name__=='__main__':
    if sys.argv[1:]==['--confirm-visual-review']:confirm()
    else:render([int(x) for x in sys.argv[1:]] or [1,2,3,4])
