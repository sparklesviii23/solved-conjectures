from pathlib import Path
import json
from domain import strata
p=Path(__file__).with_name('initial-queue.json')
p.write_text(json.dumps({'coordinates':'E_j Hermitian PSD of rank at most one, sum I; all complex phases','weight_coordinate':'max_j |tr(E_j)-3/5|','cells':[{'id':i,'closed_hull':list(map(str,pair)),'left_open':i!=0,'status':'pending'} for i,pair in enumerate(strata())]},indent=2)+'\n')
