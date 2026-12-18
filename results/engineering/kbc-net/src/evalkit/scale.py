"""Synchronized latency and allocation samples. Vlad-Andrei Pomirleanu."""
import sys,time,json,gc
import torch as t
from .scaledata import make
from .models import build
from .run import inputs
from kbc_torch.checks import finite
def timed(run):
 t.cuda.synchronize()
 start=time.perf_counter()
 x=run()
 t.cuda.synchronize()
 return x,(time.perf_counter()-start)*1000

def trial(name,n,e,low):
 t.manual_seed(0)
 m=build(name,'A').eval()
 row=dict(N=n,model=name,device=t.cuda.get_device_name(),precision='BF16 mixed' if low else 'FP32')
 stage='preprocessing'
 try:
  if n==65536:t.cuda.set_per_process_memory_fraction(64.9e9/t.cuda.get_device_properties(0).total_memory)
  with t.no_grad():
   p=inputs(name,m,e,'A')
   del p
   b,row['prep_ms']=timed(lambda:inputs(name,m,e,'A'))
   def forward():
    with t.autocast('cuda',dtype=t.bfloat16,enabled=low):
     out=m(b,lean=True) if name=='KBC-Net' else m(b)
     return finite(out['X'] if name=='KBC-Net' else out)
   stage='forward'
   forward()
   t.cuda.synchronize()
   t.cuda.reset_peak_memory_stats()
   y,row['ms']=timed(forward)
   row['peak_bytes']=t.cuda.max_memory_allocated()
   del y
  stage='step'
  m.train()
  opt=t.optim.Adam(m.parameters(),lr=1e-4)
  def step():
   opt.zero_grad(set_to_none=True)
   with t.autocast('cuda',dtype=t.bfloat16,enabled=low):
    out=m(b)
    if name=='KBC-Net':out=out['X']
    d=out.float()
    loss=finite(d.square().mean())
   loss.backward()
   finite(t.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True))
   opt.step()
   finite(list(m.parameters()))
  step()
  t.cuda.reset_peak_memory_stats()
  _,row['step_ms']=timed(step)
  row['step_peak_bytes']=t.cuda.max_memory_allocated()
  row['status']='complete'
 except t.cuda.OutOfMemoryError as ex:
  row.update(status='limit' if n==65536 else 'OOM',stage=stage,error=str(ex)[:220])
 except Exception as ex:
  row.update(status='failed',stage=stage,error=str(ex)[:220])
 return row
if __name__=='__main__':
 t.set_default_device('cuda')
 t.set_float32_matmul_precision('highest')
 name,n=sys.argv[1],int(sys.argv[2])
 e=make(n)
 rows=[trial(name,n,e,False)]
 if name!='KBC-Net':
  gc.collect()
  t.cuda.empty_cache()
  rows.append(trial(name,n,e,True))
 print(json.dumps(rows,allow_nan=False))
