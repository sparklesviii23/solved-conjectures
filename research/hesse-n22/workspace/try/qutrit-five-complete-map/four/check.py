import gzip,json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import partition,C_MIN,B
from verify import certify
from fractions import Fraction as F
def run():
    assert B==F(1689,2000) and C_MIN==F(57,100)
    leaves,keys,_=partition()
    records=json.loads(gzip.decompress(Path(__file__).with_name('corners.json.gz').read_bytes()))
    assert set(records)=={','.join(map(str,k)) for k in keys}
    for k in keys:certify(k,records[','.join(map(str,k))])
    print('EXACT four-ray floor',B,'min trace',C_MIN,'boxes',len(leaves),'vertices',len(keys))
if __name__=='__main__':
    run()
