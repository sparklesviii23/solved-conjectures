"""Rank every distinct endpoint by its combined-library margin."""
from run import *
if __name__=='__main__':
    cs=cases(True);known={x['name']:x['both'] for x in map(json.loads,open('results.jsonl'))}
    todo=[(k,v) for k,v in cs.items() if 'endpoint' in v['groups'] and k not in known]
    with ProcessPoolExecutor(7) as pool,open('endpoint-results.jsonl','w') as f:
        for row in pool.map(job,todo,chunksize=2):
            print(json.dumps(row),file=f,flush=True)
