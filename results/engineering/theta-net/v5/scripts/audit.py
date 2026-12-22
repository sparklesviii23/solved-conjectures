# (c) 2026 Vlad-Andrei Pomirleanu
"""Check text and artifact metadata, attribution, placement and resource receipts."""
import re,zipfile,os
from pathlib import Path
import limits
from seal import ROOT,CREDIT,read,sha,ensure,listing,require_test,canonical
SCAN=re.compile(read(ROOT/'protocol/scan.json')['pattern'])
def clean(text):
    ensure(CREDIT in text and not SCAN.search(text),'Text boundary')
def resource(g,d):
    ensure(g['author']==CREDIT and g['offline'] is True and g['denied']==g['charge_usd']==0,'Offline evidence')
    ensure(g['limit']==9000000000 and g['stop']==8925000000 and g['checks']>0 and
           max(g['rss_peak'],g['active_with_cache_peak'])<=g['combined_peak']<g['stop'],'Memory evidence')
    ensure(d['author']==CREDIT and d['free']>=limits.FLOOR and d['workspace']<=limits.DISK and d['data']==0
           and d['resident']<g['stop'],'Storage evidence')
def contents():
    for path in ROOT.rglob('*'):
        if path.is_relative_to(ROOT/'.work'):continue
        ensure(not path.is_symlink(),'Symlink in release')
        if path.is_file() and path.name!='RELEASE.sha256':yield path
def file_check(p):
    ensure(not SCAN.search(p.relative_to(ROOT).as_posix()),'File name')
    if p.suffix=='.npz':
        with zipfile.ZipFile(p) as z:
            ensure(z.comment==CREDIT.encode() and z.testzip() is None,'Array integrity')
            for n in z.namelist():clean(CREDIT+' '+n)
    elif p.suffix=='.bin':
        ensure(p==ROOT/'protocol/custody.bin' and p.open('rb').readline()==(CREDIT+'\n').encode(),'Inventory')
    elif p.suffix in ('.pdf','.png'):
        ensure(p.parent==ROOT/'presentation/plates','Plate location')
    else:
        text=p.read_text()
        clean(text)
        if p.suffix=='.json':
            x=read(p)
            ensure(x['author']==CREDIT,'Record attribution')
            if 'guard' in x and 'disk' in x:resource(x['guard'],x['disk'])
def scan():
    paths=list(contents())
    for p in paths:file_check(p)
    limits.space()
    return len(paths)
