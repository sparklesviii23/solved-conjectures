# (c) 2026 Vlad-Andrei Pomirleanu
import json
from pathlib import Path
import sys
def save(name,commands,timeout,gpu="L4",tasks=(),holdout=False):
    plan=dict(name=name,commands=commands,timeout=timeout,gpu=gpu,tasks=list(tasks),holdout=holdout)
    Path(f"protocol/{name}.json").write_text(json.dumps(plan,indent=2))
def train(task,seed,device,method=None):
    cmd=["omega2.benchmark",device,task,str(seed)]
    if not seed and task!="D" and not method:cmd.append("--controls")
    if method:cmd+=["--holdout",method]
    deadline={"A":1050,"D":540,"R1":250,"R2":240}[task]
    return [f"{method or task}_{seed}",cmd,deadline]
def grid(device,limit):
    return [[f"n{2**power}",["omega2.profile",device,str(2**power),"--steps","3"],150] for power in range(8,limit+1)]
if __name__=="__main__":
    for d,tag in [("metal","m4"),("cuda","l4")]:
        save("locked-ad-"+tag,[train(t,i,d) for t in ("A","D") for i in range(3)],4400,gpu=tag.upper(),tasks=("A","D"))
        save("locked-grid-"+tag,grid(d,15),580,gpu=tag.upper())
    save("locked-grid-a100",grid("cuda",16),680,gpu="A100-80GB")
    save("locked-public-l4",[train(t,i,"cuda") for t in ("R1","R2") for i in range(3)],1200,tasks=("R1","R2"))
    save("locked-holdout-l4",[train("R1",i,"cuda",m) for m in ("Dense","Pairmixer","Omega-Net","Omega2-Net") for i in range(3)],1650,holdout=True)
