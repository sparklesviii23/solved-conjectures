"""Restartable discovery, with independent databases for different score coefficients."""
from domains import grid,bands
from pathlib import Path
import os,sys,pickle
index=os.environ.get("N22PATCH","outer")
assert index in bands()
top=Path(os.environ["N22DIR"])
if index!="outer":
    os.environ["N22DIR"]=os.environ.get("N22TOP",str(top))+"/"+index
    os.environ.setdefault("N22TOP",str(top))
    Path(os.environ["N22DIR"]).mkdir(exist_ok=True)
from package import *
def init():
    dest=where/(index+".pkl")
    if dest.exists():return
    roots=list(grid(index))
    fresh={k for s,b in roots for k in boxkeys(s,b)}
    with dest.open("wb")as f:pickle.dump(([],roots,fresh),f)
def rebase():
    # Keep the original exploratory search outside the patch. All trees are
    # completely reconstructed and checked relative to the required grid on replay.
    with (where/"all.pkl").open("rb")as f:hist,tasks,news=pickle.load(f)
    good=[]
    def select(items):return [z for z in items if z[1][0]<7*4096]
    for p,s,b in hist:good.append((select(p),select(s),select(b)))
    left=select(tasks)
    fresh={k for s,b in left for k in boxkeys(s,b)}-keys(connect())
    cnt=sum(len(b)for p,s,b in good)
    print("outside patch",len(left),"left,",cnt,"missing cells,",len(fresh),"new vertices",flush=True)
    assert not cnt
    with (where/"outer.pkl").open("wb")as f:pickle.dump((good,left,fresh),f)
def main():
    if "--rebase"in sys.argv:
        assert index=="outer"
        rebase()
    init()
    if "--archive"not in sys.argv:
        run(index,8,26)
    with (where/(index+".pkl")).open("rb")as f:hist,tasks,news=pickle.load(f)
    print(index,"final",len(tasks),len(news),"gaps",sum(len(b)for _,_,b in hist),flush=True)
    produce(index,list(grid(index)))
if __name__=="__main__":main()
