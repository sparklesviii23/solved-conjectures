# (c) 2026 Vlad-Andrei Pomirleanu
"""Independent checks on the physical page, text metadata, raster output and vector fonts."""
import subprocess,re,os
from pathlib import Path
from PIL import Image
from inputs import AUTHOR,read
from custody import digest
from seal import ROOT,require
from plates import SLUGS,W,H

def check(folder,labels,proof=False,preview=False):
    folder=Path(folder)
    names={f"{k}_{ending}" for k in SLUGS for ending in ("light.pdf","light.png","dark.png")}
    require({q.name for q in folder.iterdir() if q.name!=".DS_Store"}==names,"Plate inventory")
    pattern=re.compile(read(ROOT/"protocol/scan.json")["pattern"])
    source=labels["records"]
    require(len(source)==8 and all(v["labels"]>25 and v["checked"] and v["collisions"]==0 for v in source),"Label audit")
    out={}
    path=ROOT/".work"/("proof_review" if proof else "review")
    if preview:path.mkdir(exist_ok=True,parents=True)
    for k in sorted(names):
        p=folder/k
        r=dict(author=AUTHOR,sha256=digest(p))
        if p.suffix==".png":
            with Image.open(p) as im:
                bg=(20,22,24) if "dark" in k else (255,255,255)
                require(im.size==(5000,3400) and im.mode=="RGB" and im.getpixel((0,0))==bg,"Raster format "+k)
                require(all(abs(v-300)<.02 for v in im.info["dpi"]) and im.info["Author"]==im.info["Copyright"]==AUTHOR,"Raster ownership")
                require(not pattern.search(str(im.text)),"Raster text")
                r.update(width=im.width,height=im.height,dpi=300,background=list(bg))
                if preview:
                    im.thumbnail((1440,980),Image.Resampling.LANCZOS)
                    im.save(path/k)
        else:
            def cmd(name,*args):
                return subprocess.run(["/opt/homebrew/bin/"+name,*args],check=True,capture_output=True,text=True).stdout
            info=cmd("pdfinfo",str(p))
            text=cmd("pdftotext","-layout",str(p),"-")
            font=cmd("pdffonts",str(p)).strip().splitlines()[2:]
            images=cmd("pdfimages","-list",str(p)).strip().splitlines()[2:]
            require(re.search(r"Pages:\s+1\b",info) and "1200 x 816 pts" in info and not images,"PDF page or images")
            require(font and all("HelveticaNeue" in x and x.count("yes")>=2 for x in font),"PDF typefaces")
            require(AUTHOR in text and AUTHOR in info and not pattern.search(text+info) and
                    (("LAYOUT PROOF" in text)==proof),"Publication text")
            r.update(pages=1,fonts=[s.split()[0].split("+")[-1] for s in font],images=0)
            if preview:cmd("pdftoppm","-scale-to","1440","-singlefile","-png",str(p),str(path/(k+"-page")))
        out[k]=r
    return dict(author=AUTHOR,outputs=out,labels=labels,visual_review_files=len(names))
