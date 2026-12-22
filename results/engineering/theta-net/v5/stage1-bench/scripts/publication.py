# (c) 2026 Vlad-Andrei Pomirleanu
"""Verify byte coverage, numerical evidence, page and image structure."""
from pathlib import Path
import re
import hashlib
import subprocess
import zipfile
import os
import numpy as np
from seal import ROOT,read,sha,write,ensure,CREDIT,require_test,digest,listing,QUAL,LOCK,verify_inputs
import limits
import custody
from registration import forbidden
from checks import qualification
import summary

RELEASE=ROOT/'RELEASE.sha256'
DOCUMENTS=('RESULTS.md','MATHEMATICS.md','README.md','research.md','handoff.md')
FIGURES=('fig1_accuracy_cost','fig2_field_errors','fig3_rank_order_displacement','fig4_systems')
END=ROOT/'results/custody_after.json'
REPLAY=ROOT/'results/replay.json'
def files():
    for path in ROOT.rglob('*'):
        if path.is_relative_to(ROOT/'.work') or path==RELEASE:continue
        ensure(not path.is_symlink(),'Symbolic path')
        if path.is_file():yield path
def image_check(p):
    from PIL import Image
    with Image.open(p) as im:
        ensure(im.format=='PNG' and im.width>2000 and im.height>1500 and all(abs(x-300)<.02 for x in im.info['dpi']),'Image resolution')
        ensure(im.info['Author']==im.info['Copyright']==CREDIT,'Image credit')
        ensure(im.getpixel((0,0))[:3]==((20,22,24) if '_dark' in p.stem else (255,255,255)),'Image background')
        raw=' '.join(str(t) for t in im.info.values())
        im.load()
    return raw
def pdf_check(p):
    def execute(program,*args):
        return subprocess.check_output(['/opt/homebrew/bin/'+program,*args],text=True)
    metadata=execute('pdfinfo',str(p))
    ensure(CREDIT in metadata and re.search(r'Pages:\s+1\s*$',metadata,re.M),'Page structure')
    ensure(len(execute('pdfimages','-list',str(p)).strip().splitlines())==2,'Raster object')
    fonts=execute('pdffonts',str(p)).strip().splitlines()[2:]
    ensure(fonts and all('HelveticaNeue' in f and 'TrueType' in f and re.search(r'\byes\b',f) for f in fonts),'Typefaces')
    return metadata+'\n'+execute('pdftotext',str(p),'-')
def scan():
    rx=re.compile(forbidden())
    n=0
    for p in files():
        name=p.relative_to(ROOT).as_posix()
        ensure(not rx.search(name),'File name '+name)
        if p.suffix=='.npz':
            with zipfile.ZipFile(p) as f:
                ensure(f.comment==CREDIT.encode() and all(t.endswith('.npy') for t in f.namelist()),'Array attribution')
                text=f.comment.decode()+' '+' '.join(f.namelist())
            with np.load(p,allow_pickle=False) as t:
                for k in t.files:
                    a=t[k]
                    if a.dtype.kind in 'SU':text+=' '+str(a)
                    else:ensure(np.isfinite(a).all(),'Array values')
        elif p.suffix=='.png':text=image_check(p)
        elif p.suffix=='.pdf':text=pdf_check(p)
        else:
            text=p.read_text()
            if p.suffix=='.json':
                obj=read(p)
                ensure(isinstance(obj,dict) and obj['author']==CREDIT,'Record credit '+name)
        ensure(CREDIT in text and not rx.search(text),'Text or metadata '+name)
        n+=1
    return n

def history():
    lock=require_test()
    after=custody.check()
    same=custody.compare(after)
    data=dict(author=CREDIT,lock=lock,before=sha(custody.BASE),additional=sha(custody.ARRIVAL),equal=same,after=after)
    if not END.exists() and same:write(END,data)
    ensure(same and read(END)==data,'Physical history mismatch')
    return sha(END)
def verify(write_release=False,repeat_history=True):
    lock=require_test()
    if not write_release:
        ensure(RELEASE.read_bytes()==listing(files()),'Release file inventory')
    qualification(read(QUAL));verify_inputs()
    for name in DOCUMENTS:ensure((ROOT/name).stat().st_size>500,'Document '+name)
    check=read(ROOT/'figures/index.json')
    ensure(check['lock']==lock and check['overlaps']==0 and check['inspected'] is True,'Plate review')
    expected=[s+ext for s in FIGURES for ext in ('_light.pdf','_light.png','_dark.png')]
    ensure(check['files']=={n:sha(ROOT/'figures'/n) for n in expected},'Figure bytes')
    replay=read(REPLAY)
    ensure(replay['lock']==lock and replay['summary']==summary.finish() and replay['maximum']<=2.e-6,'Recalculation')
    if repeat_history:history()
    n=scan()
    if write_release:
        ensure(not RELEASE.exists(),'Existing release')
        body=listing(files());limits.space(len(body))
        with RELEASE.open('xb') as f:f.write(body);f.flush();os.fsync(f.fileno())
    ensure(RELEASE.read_bytes()==listing(files()),'Inventory readback')
    limits.space()
    print('Release verified',n,'files',sha(RELEASE),flush=True)
