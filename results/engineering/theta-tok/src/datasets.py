# (c) 2026 Vlad-Andrei Pomirleanu
"""File-disjoint code and reports, range-disjoint prose, reference and speech splits."""
from functools import lru_cache
import gzip
import io
import json
from pathlib import Path
import subprocess
import tarfile
import numpy as np
from common import ROOT, LOCK, OUT, digest, checksum, read, record

DATA=ROOT/"data"
PARENT=ROOT.parent
CACHE=ROOT/".work"
V4=PARENT/"theta-net-v4"
SEEDS=(13,29,53)

def require():
    if not LOCK.is_file() or not (OUT/"custody/before.json").is_file():
        raise PermissionError("The evaluation boundary is closed")
    if read(OUT/"custody/before.json")["lock"]!=digest(LOCK):
        raise ValueError("Invalid measurement enrollment")

def source_files():
    root=PARENT/"theta-net-v2/.cache/env/lib/python3.12/site-packages"
    train=sorted((root/"numpy/_core/tests").glob("test*.py"))+sorted((root/"numpy/lib/tests").glob("test*.py"))
    test=sorted((root/"scipy/interpolate/tests").glob("test*.py"))+sorted((root/"scipy/linalg/tests").glob("test*.py"))
    prose=[]
    for group in ("xi-net","sigma-net","theta-net","theta-net-v2"):
        prose.extend(sorted((PARENT/group).glob("*.md")))
    hold=sorted((PARENT/"theta-net-v3").glob("*.md"))
    return dict(train_code=train,test_code=test,train_prose=prose,test_prose=hold,
                test_tex=[PARENT/"planar-trimul-paper/paper.tex"])

@lru_cache(maxsize=1)
def texts():
    require()
    paths=source_files()
    blocks={k:b"\n".join(f.read_bytes() for f in v) for k,v in paths.items()}
    for k in ("code","prose"):
        assert not set(paths["train_"+k])&set(paths["test_"+k])
    french,german,mathtext=((DATA/name).read_text(encoding="utf-8-sig")
                           for name in ("pg17489.txt","pg2229.txt","pg33283.tex"))
    def split(t):
        k=3*len(t)//4
        return t[:k].encode(),t[k:].encode()
    lang=[split(t) for t in (french,german,mathtext)]
    genome=json.loads((DATA/"reference.json").read_bytes())["dna"].upper().encode("ascii")
    if len(genome)!=2_000_000 or set(genome)-set(b"ACGTN"):
        raise ValueError("Reference extent")
    train=dict(code=blocks["train_code"], prose=blocks["train_prose"]+b"\n"+b"\n".join(t[0] for t in lang),
               reference=genome[:1_500_000])
    test=dict(code=blocks["test_code"],prose=blocks["test_prose"]+b"\n"+lang[2][1],
              reference=genome[1_500_000:])
    held=b"\n".join([lang[0][1],lang[1][1],blocks["test_tex"],lang[2][1],test["code"][:262144]])
    return train,test,held

def training_mix(seed,extent=262144):
    train,_,_=texts()
    rng=np.random.default_rng(seed)
    items=[]
    for v in train.values():
        for _ in range(extent//4096):
            i=int(rng.integers(len(v)-4096))
            items.append(v[i:i+4096])
    rng.shuffle(items)
    return b"".join(items)

def iterate_recordings():
    """Only complete FLAC members in the bounded compressed prefix are eligible."""
    require()
    with (DATA/"speech.prefix").open("rb") as f:
        try:
            with tarfile.open(fileobj=f,mode="r|gz") as t:
                for m in t:
                    if not m.isfile() or not m.name.endswith(".flac"):
                        continue
                    audio=t.extractfile(m).read()
                    if len(audio)!=m.size:
                        break
                    speaker=int(m.name.split("/")[-3])
                    yield speaker,Path(m.name).stem,audio
        except (tarfile.ReadError,EOFError):
            if f.tell()<(DATA/"speech.prefix").stat().st_size:
                raise

def audio_split():
    groups={}
    for speaker,key,data in iterate_recordings():
        groups.setdefault(speaker,[]).append((key,checksum(data)))
    eligible=sorted(k for k in groups if len(groups[k])>=3)
    if len(eligible)<3:
        raise ValueError("Fewer than three complete readers")
    k=max(1,len(eligible)//4)
    split=dict(train=eligible[:-2*k],val=eligible[-2*k:-k],test=eligible[-k:])
    assert sum(map(len,split.values()))==len(set(eligible))
    return dict(readers=split,clips={str(k):v for k,v in groups.items()},limit_per_reader=12)

def decode_flac(raw):
    cmd=["ffmpeg","-v","error","-nostdin","-threads","1","-f","flac","-i","pipe:0",
         "-f","s16le","-ac","1","-ar","16000","-threads","1","pipe:1"]
    pcm=subprocess.run(cmd,input=raw,stdout=subprocess.PIPE,check=True).stdout
    return np.frombuffer(pcm,"<i2")

def clips(split):
    roster=read(OUT/"inputs.json")["speech"]
    wanted=set(roster["readers"][split])
    if not wanted:
        raise ValueError("Empty split")
    count={k:0 for k in wanted}
    for speaker,key,data in iterate_recordings():
        if speaker in wanted and count[speaker]<roster["limit_per_reader"]:
            i=count[speaker]
            if [key,checksum(data)]!=roster["clips"][str(speaker)][i]:
                raise ValueError("Recording identity")
            count[speaker]+=1
            yield speaker,key,decode_flac(data)
        if all(c>=roster["limit_per_reader"] for c in count.values()):
            return

def assembly_words(name="7K00"):
    require()
    import gemmi
    s=gemmi.read_structure(str(V4/"data"/(name+".cif.gz")))
    data=[(a.pos.x,a.pos.y,a.pos.z) for chain in s[0] for r in chain for a in r
          if not a.element.is_hydrogen]
    return np.rint(np.array(data,"d")*1000.).astype("i4")

@lru_cache(maxsize=1)
def site_data(domain):
    if domain=="text":
        return np.frombuffer(texts()[2],"u1"),0
    if domain=="reference":
        return np.frombuffer(texts()[1]["reference"],"u1"),0
    if domain=="speech":
        return np.concatenate([x for _,_,x in clips("test")]),1
    if domain=="coordinates":
        return np.concatenate([assembly_words(k) for k in ("7K00","4V88")]),2
    if domain=="scan":
        from bridge import enter
        import os
        before=Path.cwd()
        try:
            p,_,_,_=enter()
            os.chdir(V4)
            x,faces=p.surface.read_scan("test")
            ix=np.random.default_rng(180123).permutation(len(x))[:1048576]
            z=x[ix].astype("d")
            scale=1.e6
            while np.max(np.abs(z))*scale>8.e6:
                scale/=10.
            y=np.rint(z*scale)
            if np.max(np.abs(y))>2147483647:
                raise ValueError("Scan grid")
            return y.astype("i4"),2
        finally:
            os.chdir(before)
    raise KeyError(domain)

def inputs():
    train,test,held=texts()
    stamp=lambda x:dict(bytes=len(x),sha256=checksum(x))
    desc={k:{str(p.relative_to(PARENT)):digest(p) for p in v} for k,v in source_files().items()}
    common={k:len(set(desc["train_"+k].values())&set(desc["test_"+k].values())) for k in ("code","prose")}
    data=dict(train={k:stamp(v) for k,v in train.items()},test={k:stamp(v) for k,v in test.items()},
              mixture=stamp(held),files=desc,shared_file_digests=common,speech=audio_split())
    print("Readers",data["speech"]["readers"],"mixture",len(held),flush=True)
    record(OUT/"inputs.json",data)
