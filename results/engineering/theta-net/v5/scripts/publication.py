# (c) 2026 Vlad-Andrei Pomirleanu
"""Verify the frozen scientific record, author metadata and resolution of every plate."""
from pathlib import Path
import os,re,subprocess
from seal import ROOT,QUAL,CREDIT,ensure,read,sha,write,listing,require_test,verify_inputs
import limits,custody
from audit import clean,contents,file_check,scan,resource
from checks import qualification
FIGURES=('plate_1_all_regimes_accuracy','plate_2_conservation_and_extrapolation_ablations',
         'plate_3_million_site_scaling_and_cost','plate_4_ribosome_and_million_site_fields')
ILLUSTRATIONS=ROOT/'presentation/plates'
RELEASE=ROOT/'RELEASE.sha256'
DOCUMENTS=('README.md','RESULTS.md','COMPARISONS.md','MATHEMATICS.md','research.md','handoff.md')
def image_check(p):
    from PIL import Image
    with Image.open(p) as im:
        ensure(im.format=='PNG' and im.width>4000 and im.height>3000 and
               all(abs(x-300)<.02 for x in im.info['dpi']),'Image resolution')
        ensure(im.info['Author']==im.info['Copyright']==im.info['Creator']==CREDIT,'Image credit')
        ensure(im.getpixel((0,0))[:3]==((20,22,24) if '_dark' in p.stem else (255,255,255)),'Image background')
        raw=' '.join(str(t) for t in im.info.values())
        im.load()
    clean(raw)
def pdf_check(p):
    def execute(program,*args):
        return subprocess.check_output(['/opt/homebrew/bin/'+program,*args],text=True)
    metadata=execute('pdfinfo',str(p))
    ensure(CREDIT in metadata and re.search(r'Pages:\s+1\s*$',metadata,re.M),'Page structure')
    ensure(len(execute('pdfimages','-list',str(p)).strip().splitlines())==2,'Raster object')
    fonts=execute('pdffonts',str(p)).strip().splitlines()[2:]
    ensure(fonts and all('HelveticaNeue' in f and 'TrueType' in f and re.search(r'\byes\b',f) for f in fonts),'Typefaces')
    clean(metadata+'\n'+execute('pdftotext',str(p),'-'))
def figures():
    ledger=read(ROOT/'presentation/plates.json')
    ensure(ledger['lock']==require_test(),'Plate enrollment')
    names={f+s for f in FIGURES for s in ('_light','_dark')}
    ensure(len(ledger['plates'])==8 and {x['name'] for x in ledger['plates']}==names,'Plate names')
    expected={f+'.'+ext for f in names for ext in ('pdf','png')}
    ensure({p.name for p in ILLUSTRATIONS.iterdir()}==expected,'Plate files')
    for x in ledger['plates']:
        ensure(x['overlaps']==0 and x['minimum_font']>=8.25 and x['dpi']==300,'Label checks')
        for ext,fn in [('pdf',pdf_check),('png',image_check)]:
            p=ILLUSTRATIONS/(x['name']+'.'+ext)
            ensure(sha(p)==x[ext],'Plate identity')
            fn(p)
def verify(sealing=False):
    from matrix import results
    from presentation.tables import csv_data,regions_csv
    from schur import guards
    if not sealing:ensure(RELEASE.is_file() and RELEASE.read_bytes()==listing(contents()),'Release files')
    lock=require_test()
    qualification(read(QUAL));verify_inputs()
    for path in DOCUMENTS:ensure((ROOT/path).is_file() and (ROOT/path).stat().st_size>500,'Report '+path)
    tally=scan()
    for key,again in [('execution',False),('reproduction',True)]:
        row=read(ROOT/'results'/(key+'.json'))
        ensure(row['lock']==lock and all(row[k]==v for k,v in results(again).items()),'Evaluation matrix')
    ensure((ROOT/'results/metrics.csv').read_bytes()==csv_data(),'Tabular transcription')
    ensure((ROOT/'results/regions.csv').read_bytes()==regions_csv(),'Regional transcription')
    ledger=read(ROOT/'presentation/plates.json')
    ensure(ledger['metrics']==sha(ROOT/'results/metrics.csv') and ledger['regions']==sha(ROOT/'results/regions.csv'),'Figure input hashes')
    figures()
    ensure(row['after']==custody.check()==read(custody.BASE),'Protected inventory')
    if sealing:
        ensure(not RELEASE.exists(),'Existing manifest')
        with RELEASE.open('xb') as f:f.write(listing(contents()));f.flush();os.fsync(f.fileno())
    ensure(RELEASE.read_bytes()==listing(contents()),'Publication hash')
    clean(RELEASE.read_text())
    resource(guards.receipt(),limits.record())
    print('Publication verified',tally,'files, 13 protected trees, 16 plate files, 1227 predictions, 0 altered Det16 arrays.',flush=True)
def publish():
    verify(not RELEASE.exists())
