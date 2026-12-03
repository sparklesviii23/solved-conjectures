"""Package updated certificates and the unchanged archived rational verifiers."""
from fractions import Fraction as F
import json
from pathlib import Path
import sys
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
from check_bands import HERE, ARCHIVE, BASE, METHODS, lift

def build(level,path,padding=None):
    def add(name,data):
        member=ZipInfo(name,date_time=(2026,1,1,0,0,0))
        member.compress_type=ZIP_DEFLATED
        output.writestr(member,data)
    with ZipFile(ARCHIVE) as original, ZipFile(path,'w') as output:
        for name in ('pairs.py','star_base.py','conditional.py','verify_default.py','optimal.py',
                     'verify_independent.py','slope.py','pinching.py','previous.pyz'):
            add(name,original.read(name))
        for name in original.namelist():
            if name.startswith('notes/'):
                add(name,original.read(name))
        add('__main__.py',(HERE/'zip_main.py').read_bytes())
        add('target.txt',str(level))
        index=json.loads(original.read('selected.json'))
        for name in index:
            if name.split('/')[0] not in METHODS:
                continue
            data=json.loads(original.read(name))
            if F(data['v'])==BASE:
                data=lift(data,level,padding is not None and padding.get('shift_trace',False))
                if padding is not None:
                    assert F(padding['target'])==level
                    offsets=padding.get('node_shifts',{}).get(name,[padding['shifts'][name]]*len(data['values']))
                    for row,amount in zip(data['values'],offsets,strict=True):
                        row[0]-=amount
            add(name,json.dumps(data,separators=(',',':')))
if __name__=='__main__':
    level=F(sys.argv[1])
    build(level,Path(sys.argv[2]).resolve(),json.loads(Path(sys.argv[3]).read_text()) if len(sys.argv)>3 else None)
