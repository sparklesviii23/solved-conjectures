from fractions import Fraction as F
from pathlib import Path
import json, sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parents[1]/'free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz'))
from star_base import certify_box

def check(parameters):
    assert len(parameters)==10
    return [certify_box([F(a,10**8) for a in parameters],d,True) for d in range(1,4)]

if __name__=='__main__':
    for n in sys.argv[1:]:
        try: print(n,check(json.loads((root/(n+'.json')).read_text())),flush=True)
        except AssertionError as exc: print(n,'failed',exc,flush=True)
