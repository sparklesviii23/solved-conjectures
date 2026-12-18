"""One bounded numerical validation. Vlad-Andrei Pomirleanu."""
import json,subprocess,time,os
from pathlib import Path
import modal

app=modal.App("kbc-numerical-validation")
image=(modal.Image.debian_slim(python_version="3.12")
       .pip_install("torch==2.8.0","cupy-cuda12x==13.6.0","pytest==8.4.2","numpy==2.3.3")
       .add_local_dir("src/kbc_torch","/work/src/kbc_torch")
       .add_local_dir("tests","/work/tests")
       .add_local_dir("data","/work/data")
       .add_local_file("scripts/parity.py","/work/parity.py")
       .add_local_file("results/protocol.json","/work/results/protocol.json"))

@app.function(image=image,gpu="L4",cpu=(2,2),memory=(8192,8192),timeout=240,startup_timeout=180,
              max_containers=1,min_containers=0,scaledown_window=2,retries=0,serialized=True)
def validation():
    start=time.monotonic_ns()
    gpu_info=subprocess.check_output(["nvidia-smi","--query-gpu=name,memory.total","--format=csv"],text=True)
    os.chdir("/work")
    os.environ.update(PYTHONPATH="/work/src",PYTHONDONTWRITEBYTECODE="1")
    files={"gpu.txt":gpu_info}
    for label,cmd in [('parity',['python','parity.py','cuda']),('tests',['python','-m','pytest','tests/test_cuda.py','-q','--tb=short'])]:
        r=subprocess.run(cmd,capture_output=True,text=True)
        files[label+'.txt']=r.stdout+r.stderr
        files[label+'.status']=str(r.returncode)
    for p in Path("results").glob("*cuda.json"):
        files[p.name]=p.read_text()
    return files,time.monotonic_ns()-start

def cli(*args):
    return json.loads(subprocess.check_output([".venv/bin/modal",*args,"--json"],text=True))

if __name__=="__main__":
    ledger=Path("results/modal_ledger.json")
    state=json.loads(ledger.read_text()) if ledger.exists() else dict(cap_usd=12,jobs=[])
    assert len(state['jobs'])<3 and not cli("container","list")
    job=dict(gpu="L4",timeout_s=240,retries=0,workers=1,billed_usd=None)
    state["jobs"].append(job)
    def write():
        ledger.write_text(json.dumps(state,indent=2))
    write()
    try:
        with modal.enable_output(),app.run():
            job.update(app_id=app.app_id,start_ns=time.time_ns())
            write()
            files,elapsed=validation.remote()
            job.update(runtime_ns=elapsed,end_ns=time.time_ns())
            for k,v in files.items():
                Path("results",k).write_text(v)
    finally:
        write()
        for _ in range(60):
            job["containers_after"]=len(cli("container","list"))
            write()
            if not job["containers_after"]:break
            time.sleep(2)
        assert not job["containers_after"]
