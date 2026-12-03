"""Write the record frame in the search-leader JSON format with its LP dual."""
import json,sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"search"))
import adversarial as adv
here=Path(__file__).resolve().parent
rays=adv.project(np.load(here/"record_frame.npy"))
out=adv.proposal(rays,record_dual=True)
print({k:v for k,v in out.items() if k not in("rays","dual_cost")})
(here/"record-frame.json").write_text(json.dumps(out,separators=(",",":")))
