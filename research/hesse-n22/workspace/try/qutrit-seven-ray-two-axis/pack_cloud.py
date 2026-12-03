"""Pack archived seeds and CUDA runner for a fresh Quadrillion notebook."""
import json,zipfile,sys
from pathlib import Path
p=Path(__file__).resolve().parent; old=p.parent/'qutrit-seven-ray-universal-075'
def read(name):return json.loads((old/name).read_text())
details={r['name']:r for r in read('cpu-details.json')}
seeds=[dict(r,costs=details.get(r['name'],{}).get('costs')) for r in read('seeds.json')]
seeds.extend(dict(r,name='saved-'+str(i)+'-'+r['name']) for i,r in enumerate(read('saved-costs.json')))
for i,row in enumerate(read('gpu-result.json')['hard']):
    seeds.append(dict(row['geometry'],name='previous-'+str(i),costs=row['cost']))
seeds.extend(dict(r,name='descent-'+str(i)) for i,r in enumerate(json.loads((p/'cpu_cloud_starts.json').read_text())))
with zipfile.ZipFile(sys.argv[1],'w',zipfile.ZIP_DEFLATED) as z:
    z.write(old/'cloud_search.py','cloud_search.py')
    z.write(p/'rotation_gpu.py','rotation_gpu.py')
    z.writestr('input.json',json.dumps(seeds,separators=(',',':')))
print(len(seeds))
