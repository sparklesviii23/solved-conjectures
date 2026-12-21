# (c) 2026 Vlad-Andrei Pomirleanu
"""Closed inventories. The source list has no dependency on later measurements."""
from pathlib import Path
import os,hashlib,time,stat,subprocess
from custody import digest,CREDIT as AUTHOR

ROOT=Path(__file__).resolve().parents[1]
FOLDER=ROOT/"results/theta_v3_code_lock"
PRECHECK=FOLDER/"precheck.json"
LOCK=FOLDER/"sha256_before_runs.txt"
ENROLLED=FOLDER/"enrollment.json"
RELEASE=ROOT/"RELEASE.sha256"
NOTICE="protocol/"+AUTHOR+".txt"
RUNS=ROOT/"results/locked"
DOCS=("README.md","MATHEMATICS_THETA_V3.md","RESULTS_THETA_V3.md","handoff.md","research.md")
TOOLS=("qualify.py","run_locked.py","verify_release.py","verify_published.py","publish.py",
       "build.sh","run_rtx2060.sh","verify_rtx2060.py")

def require(ok,why="Invalid record"):
    if not ok:raise ValueError(why)

def paths(public=False,pre=False):
    for base,dirs,files in os.walk(ROOT):
        folder=Path(base)
        dirs[:]=sorted(k for k in dirs if k not in (".work",".git","__pycache__"))
        for k in dirs:require(not (folder/k).is_symlink(),"Linked directory")
        for f in sorted(files):
            p=folder/f
            if p==RELEASE or f==".DS_Store":continue
            require(p.is_file() and not p.is_symlink(),"Unenrolled file")
            rel=p.relative_to(ROOT)
            name=rel.as_posix()
            require(all(c.isprintable() for c in name) and not name.startswith("-"),"File name")
            if public:yield name
            elif (rel.parts[0] in ("src","native","protocol","scripts","tests") or
                  (folder==ROOT and (p.suffix in (".py",".sh") or f in DOCS[:2])) or
                  name.startswith(("results/development/","results/phase/")) or
                  (not pre and p==PRECHECK)):
                yield name

def inventory(public=False,pre=False):
    rows=[]
    for name in sorted(paths(public,pre)):
        rows.append(digest(ROOT/name)+"  "+name+"\n")
    return "".join(rows).encode("utf-8")

def identity(data):
    return hashlib.sha256(data).hexdigest()

def validate_list(data):
    rows=data.decode("utf-8").splitlines()
    require(any(r[66:]==NOTICE for r in rows),"Inventory attribution")
    prev=""
    for row in rows:
        value,sep,index=row.partition("  ")
        require(sep and len(value)==64 and all(t in "0123456789abcdef" for t in value),"Digest field")
        require(index>prev and Path(index).as_posix()==index and not Path(index).is_absolute()
                and ".." not in Path(index).parts and not index.startswith("-"),"Inventory sort or path")
        prev=index
    require(len(rows)>1 and data.endswith(b"\n"),"Incomplete inventory")
    return len(rows)

def seal_file(p,data):
    p.parent.mkdir(exist_ok=True,parents=True)
    with p.open("xb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    p.chmod(0o444)

def verify():
    from inputs import read
    require(LOCK.exists() and ENROLLED.is_file() and PRECHECK.is_file(),"Source enrollment required")
    text=LOCK.read_bytes()
    count=validate_list(text)
    require(inventory()==text,"Changed frozen source list")
    pinned=read(ENROLLED)
    key=identity(text)
    cert=read(PRECHECK)
    require(pinned["author"]==cert["author"]==AUTHOR and pinned["lock"]==key
            and pinned["files"]==count and pinned["precheck"]==digest(PRECHECK)
            and cert["passed"] is True and cert["sources"]==identity(inventory(pre=True))
            and cert["time_ns"]<=pinned["time_ns"],"Enrollment boundary")
    return key

def enroll(out):
    from inputs import read,serialize
    require(not any(p.exists() for p in (LOCK,ENROLLED,PRECHECK,RUNS,RELEASE)),"Existing enrollment")
    require(read(out/"end.json")["stage"]=="final","Missing qualification")
    subprocess.run(["./verify_release.py","--precheck"],check=True,cwd=ROOT)
    result=read(PRECHECK)
    require(result["passed"] is True and result["attempt"]==out.name and
            result["sources"]==identity(inventory(pre=True)),"Precheck coverage")
    raw=inventory()
    count=validate_list(raw)
    seal_file(LOCK,raw)
    msg=dict(author=AUTHOR,time_ns=time.time_ns(),lock=identity(raw),files=count,
             precheck=digest(PRECHECK),exposed_assignments_before_lock=0,prelock_test_reads=0)
    seal_file(ENROLLED,serialize(msg).encode())
    for name in paths():
        p=ROOT/name
        p.chmod(0o555 if os.access(p,os.X_OK) else 0o444)
    root=verify()
    print("Enrolled",count,"files",root,flush=True)
    return root

def assignments():
    from inputs import read,ARCHIVES,REGISTER
    root=verify()
    p=ROOT.parent/"theta-net-v2"
    frozen=read(p/"protocol/inputs.json")
    record=read(ROOT.parent/"xi-net/results/holdout.json")
    require(record["manifest"]==frozen["scratch"]==digest(p/"protocol/scratch.json"),"Scratch assignment")
    require(record["sha256"]==frozen["archives"]["Scratch"],"Scratch archive")
    public={q.name:digest(q) for q in (p/"core/protocol").glob("*splits.json")}
    require(public and public==frozen["public"],"Public assignment")
    actual={k:digest(q) for k,q in ARCHIVES.items()}
    require(frozen["archives"]==actual==read(REGISTER)["archives"],"Archive set")
    return dict(author=AUTHOR,archives=actual,public=sorted(public.values()),scratch=frozen["scratch"],lock=root)

def protect():
    from inputs import read
    from custody import custody
    from inventories import compare
    old=read(ROOT/"protocol/custody.json")
    require(old["v2_lock"]=="3b417a0d233b3e731fe6d37b7fa102584d2902758d9c634432b3cf28fb0ad310","Historical lock")
    require(old["manifests"]["theta-net-v2"]["verified"]==750 and
            all(r.get("success",True) for r in old["manifests"].values()),"Missing release checks")
    require(old==custody(ROOT.parent),"Historical file change")
    other=read(ROOT/"protocol/inventories.json")
    require(other==compare(ROOT.parent),"Historical inventory change")
    return dict(author=AUTHOR,release=digest(ROOT/"protocol/custody.json"),
                sources=digest(ROOT/"protocol/inventories.json"),v2=750,v2_lock=old["v2_lock"])
