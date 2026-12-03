"""Find rigorous anchored triples among completed search records and build the exact archive."""
from pathlib import Path
import json
import zipfile
import hashlib
from cpu_flag import find_record
HERE=Path(__file__).resolve().parent
def run():
    accepted=[];inputs=[]
    for f in ('cpu_multistart.json','cpu_family.json'):
        if (HERE/f).exists():
            for case in json.loads((HERE/f).read_text()):
                if 'check' in case:
                    inputs.append(dict(case['geometry'],name=f'{f}:{case["start"]}'))
    for c in inputs:
        rec=find_record(c)
        if rec:accepted.append(rec)
    assert accepted
    data=HERE/'cpu_flag_records.json';data.write_text(json.dumps(accepted,separators=(',',':')))
    z=HERE/'cpu_flag.pyz'
    with zipfile.ZipFile(z,'w') as f:
        for name,path in [('__main__.py',HERE/'cpu_flag.py'),(data.name,data)]:
            f.writestr(zipfile.ZipInfo(name,(2020,1,1,0,0,0)),path.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
    print(len(accepted),'of',len(inputs),hashlib.sha256(z.read_bytes()).hexdigest())
if __name__=='__main__':run()
