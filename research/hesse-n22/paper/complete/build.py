"""Build the Hesse full edition from the archived workspace and published manifest.

Usage: python build.py ROOT MANIFEST OUTPUT. Requires Pandoc, Chromium, PyMuPDF,
pikepdf and ReportLab. Set CHROME to the Chromium executable on other systems.
"""
import concurrent.futures as cf
import hashlib, html, io, os, re, subprocess, sys, zipfile
from pathlib import Path
from collections import Counter
import pymupdf as fitz
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen.canvas import Canvas
import pikepdf
root,manifest,out=map(lambda x:Path(x).resolve(),sys.argv[1:4])
out.mkdir(exist_ok=True,parents=True)
here=Path(__file__).resolve().parent
chrome=os.environ.get('CHROME','/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
paths={p:h for line in manifest.read_text().splitlines() for h,p in [line.split('  ',1)] if not p.startswith('queue-four-conjectures/')}
def raw(p):
    f=root/p
    return os.readlink(f).encode() if f.is_symlink() else f.read_bytes()
def pack():
    pieces=[]; z=None; size=0
    for p,h in paths.items():
        b=raw(p)
        if hashlib.sha256(b).hexdigest()!=h:raise ValueError('Snapshot mismatch: '+p)
        if z is None or size+len(b)>180_000_000:
            if z:z.close()
            pieces.append(out/f'hesse-evidence-{len(pieces)+1:02}.zip')
            z=zipfile.ZipFile(pieces[-1],'w',zipfile.ZIP_DEFLATED,compresslevel=2);size=0
        z.writestr(p,b);size+=len(b)
    z.close()
    return pieces
pack_pool=cf.ThreadPoolExecutor(1);work=pack_pool.submit(pack)
primary=['MASTER_RESEARCH_LOG.md','RESEARCH-LOG.md','README.md','REPLAY.md','NEXT-PROOF-TARGET.md']
def order(p):
    if p in primary:return (0,primary.index(p),'')
    if p.startswith('proofs/'):return (1,0,p)
    if p.startswith('try/') and p.count('/')==1:return (2,0,p)
    if p.startswith('try/'):return (3,0,p)
    return (4,0,p)
docs=sorted((p for p in paths if p.endswith('.md')),key=order)
def title(p):
    s=raw(p).decode('utf-8',errors='replace')
    return next((x.lstrip('# ').strip() for x in s.splitlines() if x.startswith('# ')),Path(p).stem)
css="""@page{size:Letter;margin:0.72in 0.72in 0.72in 0.78in}body{font:10.4pt/1.36 Georgia,serif;color:#172933}article{break-before:page}article:first-child{break-before:auto}.record{font:9pt Helvetica;color:#1c566c;border-bottom:1px solid #477787;padding-bottom:5pt;overflow-wrap:anywhere}h1,h2,h3,h4{font-family:Helvetica,sans-serif;break-after:avoid;color:#173c4a}h1{font-size:17pt}h2{font-size:13pt}h3,h4{font-size:11pt}p{margin:5pt 0}table{border-collapse:collapse;width:100%;font-size:8.4pt;overflow-wrap:anywhere}td,th{border-bottom:.5px solid #b8c5cb;padding:3pt;text-align:left}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:8.1pt/1.3 monospace;background:#f2f5f6;padding:6pt}code,a{overflow-wrap:anywhere}code{font-size:.9em}a{color:#235465}math[display=block]{font-size:.96em;margin:7pt 0}img{max-width:100%}blockquote{margin-left:1em;border-left:2px solid #bcc;padding-left:.6em}"""
def render_record(item):
    i,p=item
    s=raw(p).decode('utf-8',errors='replace')
    b=subprocess.run(['pandoc','-f','markdown+tex_math_dollars+tex_math_single_backslash','-t','html5','--mathml','--wrap=none'],input=s,text=True,cwd=root,check=True,capture_output=True).stdout
    # Relative source links must resolve outside the original working directory.
    from urllib.parse import urljoin,quote
    base='https://github.com/sparklesviii23/solved-conjectures/blob/ed298cb7801d7264a9007f155f26668b4d3e2622/research/hesse-n22/workspace/'+quote(p)
    b=re.sub(r'href="([^"]*)"',lambda m:'href="'+html.escape(urljoin(base,html.unescape(m[1])),quote=True)+'"',b)
    return f'<article><div class="record">Record R{i:03} &nbsp; / &nbsp; {html.escape(p)}</div>{b}</article>'
with cf.ThreadPoolExecutor(6) as pool:records=list(pool.map(render_record,enumerate(docs,1)))
def print_part(item):
    idx,body=item;f=out/f'part-{idx:03}.html';pdf=f.with_suffix('.pdf')
    f.write_text('<!doctype html><meta charset=utf-8><style>'+css+'</style>'+''.join(body))
    subprocess.run([chrome,'--headless','--disable-gpu','--disable-extensions','--disable-background-networking','--no-pdf-header-footer','--user-data-dir='+str(out/f'chrome-{idx:03}'),'--print-to-pdf='+str(pdf),f.as_uri()],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True)
    return pdf
with cf.ThreadPoolExecutor(3) as pool:parts=list(pool.map(print_part,enumerate([records[i:i+12] for i in range(0,len(records),12)])))
body=fitz.open();entries=[]
def insert(path,label):
    entries.append((label,body.page_count));src=fitz.open(path);body.insert_pdf(src);src.close()
insert(root/'paper/n22-technical-report/n22-visibility.pdf','Current results in dimensions three and four')
insert(root/'paper/manuscript/main.pdf','Foundation manuscript: theorems, proofs and audit')
insert(root/'try/qutrit-pair-library/output/pdf/Partitions.pdf','Partition certificates: original technical note')
record_pages={}
for f in parts:
    doc=fitz.open(f);offset=body.page_count
    for ix,page in enumerate(doc):
        for match in re.finditer(r'Record\s+R(\d{3})\s*/',page.get_text()):record_pages[int(match[1])]=offset+ix
    body.insert_pdf(doc);doc.close()
assert set(record_pages)==set(range(1,len(docs)+1)),set(range(1,len(docs)+1))-set(record_pages)
rows_per_page=35
frontpages=2+(len(docs)+rows_per_page-1)//rows_per_page
total=frontpages+body.page_count
frontpath=out/'opening.pdf';can=Canvas(str(frontpath),pagesize=letter)
def label(t,y,size=11,font='Helvetica',color='#173c4a'):
    can.setFont(font,size);can.setFillColor(colors.HexColor(color));can.drawString(49,y,t)
def paragraph(text,y):
    from reportlab.lib.utils import simpleSplit
    for line in simpleSplit(text,'Times-Roman',12,508):
        label(line,y,12,'Times-Roman','#1e282c');y-=16
    return y-10
label('OPEN QUANTUM PROBLEMS N22     /     COMPLETE TECHNICAL EDITION',734,10)
label('Projective simulation of Hesse measurements',680,23,'Times-Bold')
label('in dimensions three and four',650,23,'Times-Bold')
label('Research record through 2 December 2026',606,13)
y=paragraph('The Hesse measurement is a qutrit measurement. Adding an orthogonal flag gives a ten-outcome measurement in dimension four. Both fixed measurements have certified thresholds. Global minimality remains open in each dimension.',562)
y=paragraph('The opening review states the current bounds. The foundation manuscript gives the earlier proofs. The numbered records preserve the derivations, failed constructions, numerical studies and verifier reports in their original wording.',y)
y=paragraph('Historical records use the bounds available on their dates. For example, the unrestricted qutrit bound increased from 177/250 to 35401/50000. The latter is the current archived certificate. The seven-ray Statement 2 remains open.',y)
y=paragraph(f'This edition contains {len(docs)} numbered research documents. The complete file contains {len(paths):,} source-snapshot entries, including {sum(p.endswith(".log") for p in paths)} log files. The reading copy has the same pages. The complete file also contains the machine-readable evidence as PDF attachments.',y)
y=paragraph('The archive uses exact for rational, algebraic or outward-rounded certificates. It uses float for numerical results. Archived conjectures, proposed tasks and unsuccessful checks retain their original status.',y)
label('Reading order',y-4,14,'Helvetica-Bold')
for j,(name,pg) in enumerate(entries):label(f'{pg+frontpages+1:>3}     {name}',y-28-19*j,10)
label(f'{record_pages[1]+frontpages+1:>3}     Research records R001 through R{len(docs):03}',y-85,10)
can.showPage()
label('Scope, provenance and use of the evidence',733,20,'Times-Bold')
y=696
for heading,txt in [
 ('1   Hesse and flagged Hesse','The Weyl-Heisenberg certificate concerns covariant measurements. The dimension-four certificate determines the flagged Hesse threshold by a matching simulator and separating functional. The global problems quantify over all finite measurements.'),
 ('2   The qutrit visibility target','The five-outcome cover treats complete weight bands. The seven-ray reduction replaces the global target with inequalities on supported costs. Exact local solutions and numerical searches test the reduction. A local solution covers only its specified geometry or neighborhood.'),
 ('3   Negative results','The three-ray obstruction excludes a proof by a single successful triple. A seven-label mixture succeeds on the same neighborhood. The weighted-response certificates exclude specific rules for assigning mixture mass. The full optimized library remains a candidate.'),
 ('4   Historical and machine evidence','The record index gives the source path and page for each Markdown document. The embedded ZIP files preserve original scripts, text handoffs, raw outputs, certificates, datasets, and historical packages. The SHA-256 manifest identifies each input. A PDF reader with attachment support or the pdfdetach command can extract the files.'),
 ('5   Snapshot boundary','Inputs come from the Hesse manifest for commit ed298cb. The separate queue of four unrelated conjectures and the auxiliary open-math-agents source checkout fall outside this edition. The five-page review and its publication replay are additional editorial material. Unrecorded conversations and unsaved calculations cannot be reconstructed.'),
 ('6   Reproduction','Extract all evidence ZIPs into one directory. Preserve the paths. Use the commands in the first review and in each experiment record. The original source documents take precedence if a long table or formula wraps in the typeset record. For earlier thresholds, use the dates and scopes of the original claims.')]:
    label(heading,y,12,'Helvetica-Bold');y=paragraph(txt,y-20)-8
can.showPage()
for i in range(0,len(docs),rows_per_page):
    label('Index of research records',740,19,'Times-Bold');label('Source paths refer to the embedded evidence. PDF bookmarks open individual records.',717,9)
    for k,p in enumerate(docs[i:i+rows_per_page],i+1):
        pg=record_pages[k]+frontpages+1;y=690-(k-i-1)*18
        name=p;size=min(9.2,470/max(can.stringWidth(name,'Helvetica',1),1))
        label(f'R{k:03}',y,9,'Helvetica-Bold');label(name,y,size) if False else None
        can.setFont('Helvetica',size);can.drawString(84,y,name);can.setFont('Helvetica',9);can.drawRightString(560,y,str(pg))
    can.showPage()
can.save()
final=fitz.open(frontpath);assert len(final)==frontpages;final.insert_pdf(body)
toc=[[1,'Scope and evidence',1],[1,'Index of research records',3]]+[[1,n,frontpages+p+1] for n,p in entries]+[[1,'Research records',frontpages+record_pages[1]+1]]+[[2,f'R{k:03}  {p}',frontpages+record_pages[k]+1] for k,p in enumerate(docs,1)]
final.set_toc(toc)
for n in range(frontpages+sum(len(fitz.open(path)) for path in [root/'paper/n22-technical-report/n22-visibility.pdf',root/'paper/manuscript/main.pdf',root/'try/qutrit-pair-library/output/pdf/Partitions.pdf']),len(final)):
    page=final[n];page.insert_text((50,page.rect.height-23),f'N22   /   Historical research record                                      Complete edition     {n+1} / {total}',fontsize=8,color=(.23,.33,.36))
final.set_metadata({'title':'Projective simulation of Hesse measurements: complete technical edition','subject':'N22 in dimensions three and four; proofs, experiments and counterexamples'})
reading=out/'hesse-reading-edition.pdf';final.save(reading,garbage=3,deflate=True);final.close()
index=out/'record-index.tsv';index.write_text('record\tpage\tsource\n'+''.join(f'R{k:03}\t{frontpages+record_pages[k]+1}\t{p}\n' for k,p in enumerate(docs,1)))
pieces=work.result();pack_pool.shutdown(); mf=out/'hesse-files.sha256';mf.write_text(''.join(f'{h}  {p}\n' for p,h in paths.items()))
extra=[mf,index,root/'paper/n22-technical-report/n22-visibility.tex',root/'paper/n22-technical-report/publication-replay.log',here/'build.py']
with pikepdf.Pdf.open(reading) as pdf:
    for f in pieces+extra:pdf.attachments[f.name]=pikepdf.AttachedFileSpec.from_filepath(pdf,f)
    pdf.save(out/'hesse-complete-edition.pdf')
print('COMPLETE',len(docs),'records;',total,'pages;',len(paths),'files;',len(pieces),'embedded archives',flush=True)
