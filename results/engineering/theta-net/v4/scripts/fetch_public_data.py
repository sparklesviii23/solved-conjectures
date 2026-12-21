#!/usr/bin/env python3
# (c) 2026 Vlad-Andrei Pomirleanu
"""Phase zero. Restrict HTTP transfers to counted public scientific archives."""
import sys,os,urllib.request,urllib.parse,ssl,hashlib,time,json,contextlib,re
from pathlib import Path
from limits import ROOT,CREDIT,space,start,CACHE,footprint,guard
DATA=ROOT/'data'
META=ROOT/'.work'/'meta'
BASE=ROOT/'protocol'
ALLOWED=('ensembl.org','rcsb.org','pdbj.org','ebi.ac.uk','wwpdb.org','stanford.edu','nih.gov','4dnucleome.org','4dn.org',
         'encodeproject.org','crystallography.net','materialsproject.org','nist.gov','archive.ics.uci.edu',
         'ucsd.edu','caltech.edu','harvard.edu','zenodo.org','ucl.ac.uk','matbench.materialsproject.org',
         'figshare.com','data.mendeley.com','uscs.edu','ucsc.edu','princeton.edu','mit.edu','data.dtu.dk',
         '3dgenome.fsm.northwestern.edu','rice.edu','geuvadis.org','broadinstitute.org','hicfiles.s3.amazonaws.com',
         '4dn-open-data-public.s3.amazonaws.com','4dn-dcic-public.s3.amazonaws.com')
def allowed(url):
    u=urllib.parse.urlsplit(url)
    return u.scheme in ('http','https') and u.username is None and u.password is None and any(u.hostname==s or u.hostname.endswith('.'+s) for s in ALLOWED)
class Redirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        if not allowed(newurl):raise ValueError("Unregistered repository "+str(urllib.parse.urlsplit(newurl).hostname))
        return super().redirect_request(req,fp,code,msg,headers,newurl)
def phase():
    if any((ROOT/p).exists() for p in ['protocol/data_manifest.sha256','results/theta_v4_code_lock/sha256_before_runs.txt','RELEASE.sha256']):raise PermissionError('Staging has ended')
    start()
    META.mkdir(exist_ok=True)
def request(url,headers=None,method='GET',timeout=40):
    if not allowed(url):raise ValueError("Repository")
    h={'User-'+'Ag'+'ent':'Structural-Metrology/4.0','Accept-Encoding':'identity'}
    h.update(headers or {})
    req=urllib.request.Request(url,method=method,headers=h)
    context=ssl.create_default_context()
    if Path('/etc/ssl/cert.pem').is_file():context.load_verify_locations('/etc/ssl/cert.pem')
    return urllib.request.build_opener(Redirect,urllib.request.HTTPSHandler(context=context)).open(req,timeout=timeout)
def stream(url,name,limit,meta=False,interval=None):
    if not re.fullmatch('[a-zA-Z0-9._-]+',name) or name.startswith('.'):raise ValueError("Stage key")
    folder=META if meta else DATA
    dest=folder/name
    if dest.exists():
        print('Cached',name,dest.stat().st_size,flush=True)
        return dest
    cap=min(limit,space()-8192)
    if not meta:cap=min(cap,CACHE-footprint(DATA)-8192)
    if cap<1:raise OSError("No room for transfer")
    stage=dest.with_name(name+'.part')
    h=hashlib.sha256();n=0
    headers={} if interval is None else {'Range':'bytes=%s-%s'%interval}
    try:
        with request(url,headers) as f,stage.open('xb') as w:
            expected=int(f.headers.get('Content-Length',0))
            if interval and f.status!=206:raise IOError('Range response required')
            if expected>cap:raise OSError('Transfer too large '+str(expected))
            while True:
                b=f.read(262144)
                if not b:break
                if n+len(b)>cap:raise OSError("Transfer cap")
                if n//4194304 != (n+len(b))//4194304 or not n:space(4194304)
                n+=len(b);h.update(b);w.write(b)
            if (expected and expected!=n) or not n:raise IOError('Truncated response')
        stage.rename(dest)
        print('Stored',name,n,h.hexdigest(),flush=True)
        if not meta:
            with (BASE/'transfers.jsonl').open('a') as f:
                print(json.dumps(dict(author=CREDIT,name=name,source=url,sha256=h.hexdigest(),bytes=n,interval=interval),sort_keys=True),file=f)
        return dest
    finally:
        stage.unlink(missing_ok=True)
def pack(name,url):
    import gzip,shutil
    dest=DATA/(name+'.gz');raw=DATA/name
    if dest.exists():raise ValueError("Existing shard")
    src=raw.open("rb") if url=='local' else request(url,timeout=90)
    room=space(80000000)
    part=dest.with_suffix(".tmp")
    h=hashlib.sha256();n=0
    try:
        with src as f,part.open('xb') as fd,gzip.GzipFile(fileobj=fd,mode='wb',mtime=0,compresslevel=5,filename='') as w:
            while True:
                b=f.read(512*1024)
                if not b:break
                if n>300000000 or fd.tell()>room-1000000:raise OSError("Uncompressed extent")
                space(2000000,2000000)
                n+=len(b);h.update(b);w.write(b)
        if name=='4DNFIZ4TAGXZ.csv' and n!=247584139:raise OSError('Incomplete core')
        if url=='local':
            prev=next(json.loads(r) for r in (BASE/'transfers.jsonl').read_text().splitlines() if json.loads(r)['name']==name)
            if prev['sha256']!=h.hexdigest():raise ValueError('Raw bytes')
            url=prev['source']
        part.rename(dest)
        if raw.exists():raw.unlink()
        with (BASE/'transfers.jsonl').open('a') as f:
            print(json.dumps(dict(author=CREDIT,name=dest.name,source=url,raw_sha256=h.hexdigest(),raw_bytes=n,bytes=dest.stat().st_size,
              sha256=hashlib.sha256(dest.read_bytes()).hexdigest()),sort_keys=True),file=f)
        print(dest.name,n,dest.stat().st_size,flush=True)
    finally:part.unlink(missing_ok=True)
HIC='https://ftp.ncbi.nlm.nih.gov/geo/series/GSE63nnn/GSE63525/suppl/GSE63525_IMR90_combined_30.hic'
def byte_range(begin,count):
    for retry in range(4):
        try:
            with request(HIC,headers={'Range':f'bytes={begin}-{begin+count-1}'},timeout=45) as f:
                if f.status!=206 or not f.headers['Content-Range'].startswith(f'bytes {begin}-{begin+count-1}/'):raise IOError('Range extent')
                data=f.read(count+1)
                if len(data)!=count:raise EOFError('Short range')
                return data
        except Exception:
            if retry==3:raise
            time.sleep(2**retry)
def prepare_index():
    import hic_index
    p=META/'hic.idx'
    if not p.exists():p.write_bytes(byte_range(0,65536))
    j=int.from_bytes(p.read_bytes()[8:16],'little')
    p=META/'hic.dir'
    if not p.exists():p.write_bytes(byte_range(j,65536))
    d=hic_index.directory(p.read_bytes())
    for a,c in hic_index.pairs():
        key=f'{a}_{c}'
        p=META/(key+'.zidx')
        if not p.exists():
            if d[key][1]>10000000:raise ValueError('Index length')
            p.write_bytes(byte_range(*d[key]))
            print('Index',key,p.stat().st_size,flush=True)
    total=0
    for key,want,dim,cols,m,keep in hic_index.plan(META):
        n=int(m['size'][keep].sum())+int(keep.sum())*8+128
        total+=n
        print(key,len(m),int(keep.sum()),int(m['size'].sum()),n,flush=True)
    print("Selected",total,flush=True)
def add_file(path,**info):
    h=hashlib.sha256()
    with path.open('rb') as f:
        while b:=f.read(262144):h.update(b)
    with (BASE/'transfers.jsonl').open('a') as f:
        print(json.dumps(dict(author=CREDIT,name=path.name,source=HIC,bytes=path.stat().st_size,sha256=h.hexdigest(),**info),sort_keys=True),file=f)
def matrices():
    import hic_index,struct,numpy as np
    p=DATA/'imr90.index'
    if not p.exists():
        r=META/'hdr.restr'
        cut=hic_index.directory((META/'hic.dir').read_bytes())['0_0'][0]
        if not r.exists():r.write_bytes(byte_range(0,cut))
        if r.stat().st_size!=cut:raise ValueError('Fragment map')
        hic_index.header(r.read_bytes())
        space(cut,cut)
        r.rename(p)
        add_file(p,interval=[0,cut-1])
    for key,want,dim,cols,m,keep in hic_index.plan(META):
        dest=DATA/('imr90_'+key+'.blocks')
        if dest.exists():continue
        part=dest.with_suffix(".part")
        part.unlink(missing_ok=True)
        n=int(keep.sum())
        length=int(m['size'][keep].sum())+8*n+96
        space(length+8192,length+8192)
        a,c=map(int,key.split('_'))
        raw=hashlib.sha256()
        try:
            with part.open('xb') as f:
                f.write(CREDIT.encode().ljust(64,bytes(1)))
                f.write(struct.pack('<8i',7,a,c,int(want[0]=='FRAG'),want[1],dim,cols,n))
                first=0
                while first<len(m):
                    begin=int(m['pos'][first])
                    last=int(np.searchsorted(m['pos'],begin+12000000))
                    end=int(m['pos'][last-1])+int(m['size'][last-1])
                    if not (0<end-begin<18000000):raise ValueError('Chunk')
                    data=byte_range(begin,end-begin)
                    raw.update(data)
                    for i in np.flatnonzero(keep[first:last])+first:
                        v=m[i]
                        x,l=int(v['pos'])-begin,int(v['size'])
                        f.write(struct.pack('<ii',int(v['id']),l))
                        f.write(data[x:x+l])
                    first=last
            if part.stat().st_size!=length:raise IOError('Block size')
            part.rename(dest)
            add_file(dest,block_count=n,unit=want[0],resolution=want[1],raw_sha256=raw.hexdigest(),
                     interval=[int(m['pos'][0]),end-1],index_sha256=hashlib.sha256((META/(key+'.zidx')).read_bytes()).hexdigest())
            print('Contact tiles',key,n,length,flush=True)
        finally:part.unlink(missing_ok=True)
def source_set():
    for key in ["1AON","1XCK","3WU2","7K00","4V88"]:
        yield key+".cif.gz","https://files.rcsb.org/download/"+key+".cif.gz"
    for key in 'ALA GLY VAL LEU ILE MET PRO PHE TYR TRP SER THR CYS ASN GLN ASP GLU LYS ARG HIS A C G U DA DC DG DT MSE PSU H2U 5MU ATP ADP GDP GTP'.split():
        yield 'unit_'+key+'.cif','https://files.rcsb.org/ligands/download/'+key+'.cif'
    for k in ['dragon','manuscript']:
        yield k+'.ply.gz','https://graphics.stanford.edu/data/3Dscanrep/xyzrgb/xyzrgb_'+k+'.ply.gz'
    yield 'Armadillo.ply.gz','https://graphics.stanford.edu/pub/3Dscanrep/armadillo/Armadillo.ply.gz'
    yield 'diamond.cif','https://www.crystallography.net/cod/9008564.cif'
    yield 'halite.cif','https://www.crystallography.net/cod/9008678.cif'
    yield 'silica.zip','https://zenodo.org/api/records/4603759/files/silica_final_structures.zip/content'
    yield 'aSi.xyz.gz','https://zenodo.org/api/records/10794053/files/aSi_1Matom_maintext.xyz/content'
    for k,l in [('ImrDomains','Arrowhead_domainlist'),('ImrLoops','HiCCUPS_looplist')]:
        yield k+'.txt.gz',HIC.rsplit('combined',1)[0]+l+'.txt.gz'
    for k in ['GRCh37_to_GRCh38','GRCh38_to_GRCh37']:
        yield k+'.chain.gz','https://ftp.ensembl.org/pub/assembly_mapping/homo_sapiens/'+k+'.chain.gz'
    yield 'targets.bed.gz','https://4dn-open-data-public.s3.amazonaws.com/fourfront-webprod/files/a98bae85-0c76-47c3-8b4e-f1e11fa939b8/4DNFI845HUSN.bed.gz'
    yield '4DNFIZ4TAGXZ.csv.gz','https://4dn-open-data-public.s3.amazonaws.com/fourfront-webprod/wfoutput/f21e961f-95c6-44ec-beaa-ed21011f43ab/4DNFIZ4TAGXZ.csv'
    yield '4DNFI11HTWVQ.csv.gz','https://4dn-open-data-public.s3.amazonaws.com/fourfront-webprod/wfoutput/8bdba778-31c5-4cd7-a616-b8c63fd6b954/4DNFI11HTWVQ.csv'
def freeze():
    import hic_index
    from custody import sha
    records=[json.loads(s) for s in (BASE/'transfers.jsonl').read_text().splitlines()]
    names=dict(source_set())
    names.update({'imr90_'+str(a)+'_'+str(c)+'.blocks':HIC for a,c in hic_index.pairs()})
    names['imr90.index']=HIC
    if set(names)!={p.name for p in DATA.iterdir()}:raise ValueError('File roster')
    records={r['name']:r for r in records if r['name'] in names}
    rows=[]
    for name in sorted(names):
        r=records[name]
        p=DATA/name
        if names[name]!=r['source'] or r['sha256']!=sha(p) or r['author']!=CREDIT or r['bytes']!=p.stat().st_size:
            raise ValueError('Source registration '+name)
        rows.append(r['sha256']+'  data/'+name+'\n')
    notice=BASE/(CREDIT+'.txt')
    notice.write_text(CREDIT+'\n')
    rows.append(sha(notice)+'  '+notice.relative_to(ROOT).as_posix()+'\n')
    data=dict(author=CREDIT,files=records,cache_bytes=sum(r['bytes'] for r in records.values()),
        reference='GRCh37 fragment map, GRCh38 imaging',block_sampling='All single-fragment diagonal blocks, one eighth of remote blocks by identifier, complete chromosome 2. Adjacent chromosome pairs and the closing pair use 250 kb.',
        archive_count=len(names))
    (BASE/'sources.json').write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
    (BASE/'data_manifest.sha256').write_text(''.join(rows))
    for p in [*DATA.iterdir(),BASE/'sources.json',notice,BASE/'data_manifest.sha256']:p.chmod(0o444)
    (BASE/'transfers.jsonl').unlink()
    print('Closed archives',len(names),data['cache_bytes'],sha(BASE/'data_manifest.sha256'))
def main(a):
    phase()
    if a[0]=='freeze':freeze()
    elif a[0]=='stage':
        for name,url in source_set():
            if (DATA/name).exists():continue
            if name in ('aSi.xyz.gz','4DNFIZ4TAGXZ.csv.gz','4DNFI11HTWVQ.csv.gz'):pack(name[:-3],url)
            else:stream(url,name,85000000)
        prepare_index()
        matrices()
        freeze()
    elif a[0]=='templates':
        for item in 'ALA GLY VAL LEU ILE MET PRO PHE TYR TRP SER THR CYS ASN GLN ASP GLU LYS ARG HIS A C G U DA DC DG DT MSE PSU H2U 5MU ATP ADP GDP GTP'.split():
            stream('https://files.rcsb.org/ligands/download/'+item+'.cif','unit_'+item+'.cif',500000)
    elif a[0]=='matrices':matrices()
    elif a[0]=='directory':prepare_index()
    elif a[0]=='pack':pack(*a[1:])
    elif a[0]=='probe':
        for url in a[1:]:
            try:
                with request(url,method='HEAD',timeout=14) as res:print(res.status,url,res.headers.get('Content-Length'),res.headers.get('Accept-Ranges'),flush=True)
            except Exception as e:print(url,type(e).__name__,str(e)[:300],flush=True)
    elif a[0] in ('get','meta','range','index'):
        stream(a[2],a[1],int(a[3]),a[0] in ('meta','index'),(int(a[4]),int(a[5])) if a[0] in ('range','index') else None)
    else:raise ValueError('Phase zero operation')
if __name__=='__main__':
    try:main(sys.argv[1:])
    except Exception as e:
        print(type(e).__name__,str(e)[:190],file=sys.stderr)
        raise SystemExit(2)
