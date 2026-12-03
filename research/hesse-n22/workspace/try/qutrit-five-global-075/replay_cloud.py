from pathlib import Path
import numpy as np
from cloud import gpu,optimize
from fibre import geometries
import subprocess,sys
root=Path(__file__).resolve().parent
sample=np.stack([r for _,_,r,_,_ in geometries()])
effects=sample[:,:,:,None]*sample[:,:,None,:].conj()
values=[];residuals=[]
for batch in np.array_split(effects,9):
    v,r=optimize(gpu(batch),640)
    values.extend(v.tolist());residuals.extend(r.tolist())
print('CUDA_FIBRE',len(values),min(values),max(residuals),flush=True)
subprocess.run([sys.executable,str(root/'fibre.py')],check=True)
for file,args,invalid in [('verify.py',[],False),('verify_fibre.py',[],False),('region.py',['volume'],False),
                          ('verify.py',['badslot'],True),('verify.py',['overreach'],True),('verify_fibre.py',['omit'],True)]:
    result=subprocess.run([sys.executable,'-IS',str(root/file),*args],cwd='/tmp',capture_output=True,text=True)
    if invalid:
        assert result.returncode and 'AssertionError' in result.stderr
        print('REJECTED',file,args,flush=True)
    else:
        print(result.stdout,flush=True)
        if result.returncode:print(result.stderr,flush=True)
        result.check_returncode()
print('FIVE_REPLAY_DONE',flush=True)
