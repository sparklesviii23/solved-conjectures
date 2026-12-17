"""Single-use, time-bounded worker. The mounted image is unchanged."""
def execute_once(key,once,req,archive):
    import os, json, time, io, shutil, hashlib, subprocess, sys, tarfile, threading
    from pathlib import Path
    if not once.put(key,True,skip_if_exists=True):raise RuntimeError("Duplicate call refused")
    start=time.monotonic()
    def sha(path):
        with Path(path).open("rb") as stream:return hashlib.file_digest(stream,"sha256").hexdigest()
    card=subprocess.check_output(["nvidia-smi","--query-gpu=name,memory.total,driver_version","--format=csv,noheader"],text=True,timeout=10).strip()
    if req["gpu"].split("-")[0] not in card:raise RuntimeError(card)
    stock=Path.cwd()
    import tempfile
    root=Path(tempfile.mkdtemp(prefix="revision-"))
    if hashlib.sha256(archive).hexdigest()!=req["archive_sha256"]:raise RuntimeError("Input checksum mismatch")
    with tarfile.open(fileobj=io.BytesIO(archive)) as bundle:
        for member in bundle:
            if not member.isfile() or Path(member.name).is_absolute() or ".." in Path(member.name).parts:raise RuntimeError("Invalid input path")
            p=root/member.name
            p.parent.mkdir(parents=True,exist_ok=True)
            with p.open('xb') as f:shutil.copyfileobj(bundle.extractfile(member),f)
    for name,digest in req["files"].items():
        if sha(root/name)!=digest:raise RuntimeError("Source mismatch "+name)
    if req.get("nucleo"):
        cache=stock/"release_data"
        rd=root/"release_data";rd.mkdir(exist_ok=True)
        for parent in ("ccd_cache","custom_ccd"):
            if (cache/parent).is_dir():(rd/parent).symlink_to(cache/parent)
        (rd/"checkpoints").mkdir(exist_ok=True)
        for k,digest in req["weights"].items():
            f=cache/"checkpoints"/(k+".pt")
            if sha(f)!=digest:raise RuntimeError("Weight mismatch "+k)
            (rd/"checkpoints"/f.name).symlink_to(f)
    os.chdir(root)
    Path("out").mkdir()
    Path("spec.json").write_text(json.dumps(req["spec"]))
    env=dict(os.environ,PYTHONPATH=str(root),PYTHONUNBUFFERED="1",OMP_NUM_THREADS="2",
             LAYERNORM_TYPE="torch",PYTHONDONTWRITEBYTECODE="1",CUBLAS_WORKSPACE_CONFIG=":4096:8",
             MKL_NUM_THREADS="2",OPENBLAS_NUM_THREADS="2",WANDB_MODE="disabled")
    print("BEGIN",key,card,req["models"],flush=True)
    with open("capture.log","w") as log:
        proc=subprocess.Popen([sys.executable,*req["command"]],env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,errors="replace",start_new_session=True)
        def terminate():
            import signal
            try:os.killpg(proc.pid,signal.SIGKILL)
            except ProcessLookupError:pass
        timer=threading.Timer(max(1,req["timeout"]-req["tail"]-(time.monotonic()-start)),terminate)
        timer.start()
        try:
            for line in proc.stdout:
                log.write(line)
                if line.startswith(("STUDY ","ERROR","Traceback","RuntimeError","ValueError","AssertionError","ImportError","ModuleNotFoundError","KeyError","TypeError","AttributeError")):print(line.rstrip()[-470:],flush=True)
            rc=proc.wait(timeout=10)
        finally:timer.cancel()
    log=Path("capture.log").read_text()[-1500000:]
    buf=io.BytesIO()
    n=0;limit=req["max_bytes"]
    with tarfile.open(fileobj=buf,mode="w:gz",compresslevel=2) as tar:
        for p in sorted(Path("out").rglob("*")):
            if not p.is_file() or p.is_symlink() or p.name.endswith(".tmp"):continue
            if buf.tell()+p.stat().st_size>limit:rc=120;log+="\nReturn size bound exceeded\n";break
            tar.add(p,arcname=str(p));n+=1
    result=buf.getvalue()
    meta=dict(device=card,returncode=rc,seconds=time.monotonic()-start,file_count=n,bytes=len(result),output_sha256=hashlib.sha256(result).hexdigest())
    print("RETURN",key,meta,flush=True)
    return meta,log,result
