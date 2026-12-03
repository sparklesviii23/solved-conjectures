"""Standard-library replay of the coupled-minimiser split certificates. Run: python3 -IS verify_coupled.py"""
import gzip,json,sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here.parent/n) for n in ("cert","search")]
from verify_primal import verify_data
from verify_sub_hesse import verify_witness
dual=json.loads(gzip.decompress((here/"coupled-dual.json.gz").read_bytes()))
primal,=json.loads(gzip.decompress((here/"coupled-primal.json.gz").read_bytes()))
for key in ("rays","rays_denom","center_radius"): assert primal[key]==dual[key]
verify_data(primal); verify_witness(dual)
