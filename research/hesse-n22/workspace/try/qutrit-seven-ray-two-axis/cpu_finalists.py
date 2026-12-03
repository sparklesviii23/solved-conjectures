"""Re-solve distinct GPU finalists with the residual-constrained SOCP and unrestricted ternary SDP."""
from cpu_conic import *
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
def prepare(gpu):
    cases={}
    for path in gpu:
        data=json.loads(Path(path).read_text())
        for row in data['hard']:
            c=row['geometry'];r=unpack(c['r'])
            key=sha256(np.ascontiguousarray(r).tobytes()).hexdigest()
            if key not in cases:cases[key]=dict(c,names=[])
            cases[key]['names'].append(row['name'])
    return list(cases.values())
def run(c):
    r=check(c,True);r['names']=c['names'];return r
if __name__=='__main__':
    data=prepare(sys.argv[2:]);out=Path(sys.argv[1]);res=[]
    print('unique',len(data),flush=True)
    with ProcessPoolExecutor(max_workers=3) as pool:
        for q in pool.map(run,data):
            res.append(q);out.write_text(json.dumps(res))
            print(q['name'],q['rotation'],q['repeat'],q['unrestricted'],flush=True)
