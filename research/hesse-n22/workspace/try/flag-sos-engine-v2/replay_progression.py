"""Convert the archived numerical lower-end dual at each stage and certify its score."""
import json
from pathlib import Path
import sys
from fractions import Fraction as F
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from verify_flag_sos_v2 import build_model,check_certificate,rationalized_dual,read_json,VerificationError
from model_v2 import STAGES
def main():
    results={}
    for path in sorted(root.glob('runs*/dual_*.json')):
        raw=read_json(path)
        stage=raw['stage']
        model=build_model(F(raw['v']),stage)
        for precision in (20,24,16,12):
            try:
                result=check_certificate(rationalized_dual(raw,model,precision),model)
            except (VerificationError,ValueError) as ex:
                err=str(ex)
            else:
                results[stage]=dict(v=str(raw['v']),strict_net_margin=str(result.margin),
                                    digits=precision,input=str(path.relative_to(root)))
                print(stage,raw['v'],float(result.margin),flush=True)
                break
        else:
            results[stage]=dict(input=str(path.relative_to(root)),error=err)
    return {s:results[s] for s in STAGES if s in results}
if __name__=='__main__':
    (root/'exact_progression.json').write_text(json.dumps(main(),indent=2)+'\n')
