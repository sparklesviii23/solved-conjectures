"""Standard-library replay of both record-frame certificates. Run: python3 -IS verify_record.py"""
import gzip,json,sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/"cert")); sys.path.insert(0,str(here.parent/"search"))
import verify_primal,verify_sub_hesse
with gzip.open(here/"record-dual.json.gz","rt") as f: dual=json.load(f)
verify_sub_hesse.verify_witness(dual)
cases=json.loads(gzip.decompress((here/"record-primal.json.gz").read_bytes()))
for case in cases: verify_primal.verify_data(case)
# same exact centre in both certificates
c=cases[0]
print("same nominal rays:", c.get("rays")==dual["rays"] if "rays" in c else [k for k in c][:12])
