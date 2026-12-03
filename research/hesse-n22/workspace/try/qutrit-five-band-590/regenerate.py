"""Generate the portable certificate using archived CUDA records and local CPU fits."""
from pathlib import Path
import gzip
import json
import sys
import zipfile

root = Path(__file__).resolve().parent
sys.path.append(str(root.parent/'qutrit-five-equal-cover'))
from cover import partition
from verify import certify
from propose import FullSDP, cpu_groups, frame, pack

def main():
    source = root.parent/'qutrit-five-band-595/verify_band_595.pyz'
    with zipfile.ZipFile(source) as bundle:
        old = json.loads(gzip.decompress(bundle.read('corners.json.gz')))
    solver = FullSDP(4)
    records = {}
    reused = replaced = new = 0
    for key in partition()[1]:
        name = ','.join(map(str, key))
        if name in old:
            try:
                certify(key, old[name])
            except AssertionError:
                replaced += 1
            else:
                records[name] = old[name]
                reused += 1
                continue
        else:
            new += 1
        record = pack(cpu_groups(solver, frame(key)))
        certify(key, record)
        records[name] = record
    print('CUDA records reused',reused,'CPU replacements',replaced,'CPU new vertices',new)
    blob = gzip.compress(json.dumps(records,sort_keys=True,separators=(',',':')).encode(),mtime=0)
    with zipfile.ZipFile(root/'verify_band_590.pyz','w') as bundle:
        for name in ('band.py','cover.py','verify.py'):
            bundle.writestr(zipfile.ZipInfo(name),(root/name).read_bytes())
        bundle.writestr(zipfile.ZipInfo('corners.json.gz'),blob)
        bundle.writestr(zipfile.ZipInfo('__main__.py'),'from band import main\nmain()\n')

if __name__=='__main__':
    main()
