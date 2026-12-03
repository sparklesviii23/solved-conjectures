import gzip,json
from pathlib import Path
from fractions import Fraction as F
from fibres import parameters,U,node_error,box_for
def fit():
 p=Path(__file__).parent
 boxes=[]
 for filename,prefix,count in [('gpu.json','phase',12),('alt.json','alt',16)]:
  w,_=parameters(count)
  data=json.loads((p/filename).read_text())
  for record in data['strata']:
    k=record['k'];shape=list(map(F,record['shape']))
    groups=json.loads(gzip.decompress((p/f'{prefix}-{k}.json.gz').read_bytes()))
    error=node_error(shape,groups,count)
    node=next(F(n,10000) for n in range(int(w*10000)-1,7550,-1)
              if (1-F(n,10000)/w)/3>F(n,10000)/w*(2/U-1)*error)
    widths=box_for(shape,node,count)
    boxes.append({'file':f'{prefix}-{k}.json.gz','k':k,'center':list(map(str,shape)),'halfwidths':list(map(str,widths)),'node_visibility':str(node),'angular_grid':count,'folds':'full two-torus'})
    print(k,'node',float(node),'widths',list(map(float,widths)),flush=True)
 (p/'boxes.json').write_text(json.dumps(boxes,indent=2)+'\n')
if __name__=='__main__':fit()
