# (c) 2026 Vlad-Andrei Pomirleanu
"""Local offline entry point. Install the socket boundary before loading dependencies."""
import os
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
# Start with the local audit hook even if an outer interpreter has its own site policy.
import importlib.util
def boundary():
    path=ROOT/"sitecustomize.py"
    value=sys.modules.get("sitecustomize")
    if value is not None and getattr(value,"ACTIVE",False) and Path(value.__file__).resolve()==path:
        return value
    spec=importlib.util.spec_from_file_location("sitecustomize",path)
    local=importlib.util.module_from_spec(spec)
    sys.modules["sitecustomize"]=local
    spec.loader.exec_module(local)
    return local
sitecustomize=boundary()

def enter():
    if not getattr(sitecustomize,'ACTIVE',False):
        raise SystemExit("Local boundary missing")
    os.chdir(ROOT)
    work=ROOT/".work"
    for part in ("home","tmp","cache","mpl","cache/clang"):
        (work/part).mkdir(parents=True,exist_ok=True)
    env=dict(PYTHONDONTWRITEBYTECODE="1",PYTHONNOUSERSITE="1",
             PYTHONPATH=os.pathsep.join(map(str,(ROOT,ROOT/"src",ROOT/"scripts"))),
             TMPDIR=str(work/"tmp"),HOME=str(work/"home"),XDG_CACHE_HOME=str(work/"cache"),
             MPLCONFIGDIR=str(work/"mpl"),CLANG_MODULE_CACHE_PATH=str(work/"cache/clang"),
             UV_OFFLINE="1",PIP_NO_INDEX="1",PIP_DISABLE_PIP_VERSION_CHECK="1",
             PYTHONHASHSEED="0",VECLIB_MAXIMUM_THREADS="4",OMP_NUM_THREADS="2",OPENBLAS_NUM_THREADS="1")
    if sys.platform=="darwin":
        python=ROOT.parent/"theta-net-v2/.cache/env/bin/python"
        env["PATH"]=str(python.parent)+os.pathsep+os.environ.get("PATH","")
        enclosed=os.environ.get("THETA_BOUNDARY")==str(ROOT)
        if enclosed and (sys.flags.no_site or Path(sys.prefix)!=python.parents[1]):
            os.execve(str(python),[str(python),"-B",*sys.argv],dict(os.environ,**env))
        if not enclosed:
            if not python.is_file(): raise RuntimeError("Missing local arithmetic environment")
            arg=sys.argv.copy()
            arg[0]=str(Path(arg[0]).resolve())
            profile=('(version 1)(allow default)(deny network*)'
                     f'(deny file-write* (subpath "{ROOT.parent.parent}"))'
                     f'(allow file-write* (subpath "{ROOT}"))')
            os.execve("/usr/bin/sandbox-exec",["sandbox-exec","-p",profile,str(python),"-B",*arg],
                      dict(os.environ,THETA_BOUNDARY=str(ROOT),**env))
    elif sys.flags.no_site:
        os.execve(sys.executable,[sys.executable,"-B",*sys.argv],dict(os.environ,**env))
    os.environ.update(env)
    sys.path[0:0]=env['PYTHONPATH'].split(os.pathsep)
    if not sys.flags.optimize==0: raise ValueError("Enabled assertions required")
    if os.environ.get("THETA_NUMERIC")=="1":
        from omega import guards
        guards.install()
