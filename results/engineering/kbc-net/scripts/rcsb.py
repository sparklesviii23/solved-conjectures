"""Experimental single-chain search. Vlad-Andrei Pomirleanu."""
import requests,json,gzip,concurrent.futures,time
from pathlib import Path
out=Path('data/raw/pdb')
out.mkdir(exist_ok=True)
def term(k,v,o='equals'):
 return dict(type='terminal',service='text',parameters=dict(attribute=k,operator=o,value=v))
q=dict(query=dict(type='group',logical_operator='and',nodes=[term('rcsb_entry_info.deposited_polymer_entity_instance_count',1),term('entity_poly.rcsb_entity_polymer_type','RNA','exact_match'),term('rcsb_entry_info.resolution_combined',3.5,'less_or_equal'),term('entity_poly.rcsb_sample_sequence_length',40,'greater_or_equal'),term('entity_poly.rcsb_sample_sequence_length',320,'less_or_equal')]),return_type='entry',request_options=dict(return_all_hits=True,results_content_type=['experimental']))
p=out/'query.json'
if not p.exists():
 r=requests.get('https://search.rcsb.org/rcsbsearch/v2/query',params={'json':json.dumps(q)},timeout=40)
 print(r.status_code,r.text[:250],flush=True)
 r.raise_for_status()
 p.write_text(json.dumps(dict(query=q,result=r.json())))
ids=sorted(x['identifier'] for x in json.loads(p.read_text())['result']['result_set'])
print(len(ids),flush=True)
def download(i):
 p=out/(i+'.cif.gz')
 if p.exists():return
 for _ in range(3):
  try:
   r=requests.get('https://files.rcsb.org/download/'+p.name,timeout=25)
   r.raise_for_status()
   assert gzip.decompress(r.content).startswith(b'data_')
   p.write_bytes(r.content)
   return
  except Exception:time.sleep(2)
 print('unavailable',i,flush=True)
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(download,ids))
