"""One sequential worker per application. Vlad-Andrei Pomirleanu."""
import os,time,json,subprocess,sys
from pathlib import Path
import modal
phase=sys.argv[1]
gpu='A100-80GB' if phase in ('scale80','pair80') else 'L4'
limit=int(sys.argv[2])
assert 0<limit<=15000
spec=json.loads(Path('results/design.json').read_text())
app=modal.App("kbc-"+phase.lower())
image=(modal.Image.debian_slim(python_version="3.12")
 .pip_install("torch==2.8.0","cupy-cuda12x==13.6.0","pytest==8.4.2","numpy==2.3.3")
 .add_local_dir("src","/work/src")
 .add_local_file("results/design.json","/work/results/design.json"))
if phase=='audit':
 image=image.add_local_dir('tests','/work/tests').add_local_file('scripts/parity.py','/work/parity.py').add_local_file('results/protocol.json','/work/results/protocol.json')
 for file in list(Path('data').glob('val*.npz'))+[Path('data/bench_a_val.pkl')]:
  image=image.add_local_file(str(file),'/work/'+str(file))
tasks=['A','D'] if phase in ('AD','smoke') else ['R1','R2'] if phase in ('public','sample') else []
if 'R1' in tasks:image=image.add_local_file('results/public.json','/work/results/public.json')
for task in tasks:image=image.add_local_file(f'data/jobs/{task}.pkl',f'/work/data/jobs/{task}.pkl')

@app.function(image=image,gpu=gpu,cpu=(2,2),memory=(12288,12288),timeout=limit,startup_timeout=180,
              max_containers=1,min_containers=0,scaledown_window=2,retries=0,serialized=True)
def worker(commands):
 result=[]
 for item in run_cases(commands):
  print(item[0],item[-1],flush=True)
  result.append(item)
 return result

def run_cases(commands):
 start=time.monotonic_ns()
 os.chdir('/work')
 os.environ.update(PYTHONPATH='/work/src',PYTHONDONTWRITEBYTECODE='1',OMP_NUM_THREADS='2')
 yield ('device',subprocess.check_output(['nvidia-smi','--query-gpu=name,memory.total','--format=csv'],text=True),0)
 for key,args,timeout in commands:
  try:
   p=subprocess.run(['python','-m',*args],capture_output=True,text=True,timeout=timeout)
   if p.returncode:yield ('error',key+'\n'+p.stderr[-3000:],time.monotonic_ns()-start)
   else:yield(key,json.loads(p.stdout),time.monotonic_ns()-start)
  except Exception as e:yield('error',key+' '+str(e),time.monotonic_ns()-start)
 yield('done',None,time.monotonic_ns()-start)

def containers():
 return json.loads(subprocess.check_output(['.venv/bin/modal','container','list','--json'],text=True))
def main():
 ledger=Path('results/modal_ledger.json')
 state=json.loads(ledger.read_text())
 assert not containers()
 reserve=(limit+240)*(3.1 if gpu!='L4' else 1.05)/3600+.04
 used=sum(float(j.get('billed_usd') or j['reserve']) for j in state['jobs'])
 assert used+reserve<11.85
 if 'R1' in tasks:assert reserve+sum(j['reserve'] for j in state['jobs'] if j.get('phase') in ('public','sample'))<5
 commands=[]
 smoke=phase in ('smoke','sample')
 for task in tasks:
  for name in spec['models']:
   for seed in ([0] if smoke else spec['seeds']):
    key=f'{phase if smoke else "L4"}_{task}_{name}_{seed}'
    if not Path('results',key+'.json').exists():
     commands.append((key,['evalkit.run',task,name,str(seed)]+(['smoke'] if smoke else []),spec['budgets'][task]+(500 if task.startswith('R') else 240)))
 if phase=='audit':commands=[('audit',['evalkit.recheck'],190)]
 elif not tasks:
  for name in spec['models']:
   for n in spec['sizes']:
    if n>32768 and (gpu=='L4' or name in ('Dense','Pairmixer')):continue
    key=f'{phase}_{name}_{n}'
    if not Path('results',key+'.json').exists():commands.append((key,['evalkit.scale',name,str(n)],1200 if gpu!='L4' and name=='Dense' and n==4096 else 180))
 if phase=='pair80':commands=[c for c in commands if c[0] in ('pair80_Dense_4096','pair80_KBC-Net_4096')]
 if len(sys.argv)>3:commands=[c for c in commands if any(q in c[0] for q in sys.argv[3:])]
 assert commands
 job=dict(phase=phase,gpu=gpu,timeout_s=limit,reserve=reserve,workers=1,retries=0,billed_usd=None,errors=[])
 state['jobs'].append(job)
 def write():
  ledger.write_text(json.dumps(state,indent=2))
 try:
  with app.run(detach=True):
   job.update(app_id=app.app_id,start_ns=time.time_ns())
   write()
   call=worker.spawn(commands)
   job['call_id']=call.object_id
   write()
   while True:
    try:
     records=modal.FunctionCall.from_id(job['call_id']).get(timeout=180)
     break
    except TimeoutError:continue
    except (modal.exception.ConnectionError,OSError):
     time.sleep(20)
   for k,v,ns in records:
    job['runtime_ns']=ns
    print(k,str(v)[:90],flush=True)
    if k=='error':job['errors'].append(v)
    elif k=='device':job['device']=v
    elif k=='done':job['end_ns']=time.time_ns()
    else:Path('results',k+'.json').write_text(json.dumps(v,allow_nan=False))
    write()
 finally:
  for _ in range(60):
   job['containers_after']=len(containers())
   write()
   if not job['containers_after']:break
   time.sleep(2)
  assert job['containers_after']==0
if __name__=='__main__':main()
