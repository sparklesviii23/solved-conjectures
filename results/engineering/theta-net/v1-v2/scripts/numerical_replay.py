# (c) 2026 Vlad-Andrei Pomirleanu
"""Restore the complete fitted trajectory and all qualification fields in fresh processes."""

from bootstrap import start, environment, PYTHON

if __name__=="__main__":
    start()

import fcntl,sys,subprocess,tempfile
from pathlib import Path
import sitecustomize
from inputs import read,AUTHOR
from compare import CASES,ENGINES,MODES,cases,fit,capture,signature
from theta.model import initialize,preprocess
from omega.runtime import setup
from omega import guards
from evidence import archive,require

PHASE=Path("results/phase")


def equal(left,right):
    require(set(left)==set(right),"Field set changed")
    for key,v in left.items():
        w=right[key]
        require(v.shape==w.shape and v.dtype==w.dtype,"Changed field layout")
        require(v.tobytes()==w.tobytes(),"Changed qualification field "+key)
    return sum(v.nbytes for v in left.values())


def inventory(folder):
    record=read(folder/"fit.json")
    files=[folder/"fitted.npz"]
    files.extend(folder/f"{mode}_{engine}_{name}.npz" for engine in ENGINES for mode in MODES for name in CASES)
    from zipfile import ZipFile
    nbytes=0
    count=0
    for p in files:
        with ZipFile(p) as z:
            require(z.comment==AUTHOR.encode())
            for key in z.infolist():
                with z.open(key) as f:
                    from numpy.lib import format
                    version=format.read_magic(f)
                    require(version==(1,0),"Qualification archive format")
                    size,_,dtype=format.read_array_header_1_0(f)
                    require(not dtype.hasobject and dtype.itemsize>0)
                    from math import prod
                    data=prod(size)*dtype.itemsize
                    require(f.tell()+data==key.file_size,"Qualification array extent")
                    nbytes+=data
                    count+=1
    return dict(training_steps=len(record["steps"]),weights=record["weights"],
                cases=len(files)-1,arrays=count,bytes=nbytes,changed_bytes=0)


def refit(folder):
    with tempfile.TemporaryDirectory(dir=".cache") as path:
        current=Path(path)
        fit(current)
        require(read(current/"fit.json")==read(folder/"fit.json"),"Training trajectory")
        return equal(archive(current/"fitted.npz"),archive(folder/"fitted.npz"))


def one(folder,engine):
    o=setup(engine)
    fitted=archive(folder/"fitted.npz")
    total=0
    for mode in MODES:
        records=read(folder/f"{mode}_{engine}.json")["records"]
        names=set()
        for name,task,seed,e,bias in cases():
            require(name not in names,"Repeated case")
            names.add(name)
            w=initialize(seed) if mode=="initial" else fitted
            require(signature(w)==records[name]["weights"],"Changed state")
            actual=capture(o,preprocess(o,e,task),w,o.array(e["X"]),bias)
            total+=equal(archive(folder/f"{mode}_{engine}_{name}.npz"),actual)
            require(records[name]["signatures"]==[signature(actual)]*3,"Changed calculation")
            del actual
        require(names==set(CASES),"Incomplete replay")
    return total


def verify(folder=PHASE):
    """The fresh fit and the three backend passes have disjoint device intervals."""
    total=0
    for part in ("training",*ENGINES):
        command=[str(PYTHON),"-B","scripts/numerical_replay.py",str(folder),part]
        result=subprocess.check_output(command,env=environment(),text=True)
        amount=int(result.strip().splitlines()[-1])
        require(amount>0,"Empty qualification replay")
        total+=amount
        print("Reconstructed",part,amount,"bytes",flush=True)
    expected=inventory(folder)
    require(expected["bytes"]==total,"Qualification byte count")
    return expected


if __name__=="__main__":
    require(len(sys.argv)==3 and sys.argv[2] in ("training",*ENGINES))
    folder=Path(sys.argv[1])
    with open(".cache/device.lock","a+") as guard:
        fcntl.flock(guard,fcntl.LOCK_EX|fcntl.LOCK_NB)
        total=refit(folder) if sys.argv[2]=="training" else one(folder,sys.argv[2])
        require(guards._installed and guards.high_water<=guards.LIMIT)
        require(sitecustomize.ACTIVE and not sitecustomize.ATTEMPTS)
        print(total)

