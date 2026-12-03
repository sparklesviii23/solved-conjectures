"""Reconstruct archived 426 inputs and minimize the full rotation rule on each."""
from cpu_conic import *
sys.path.insert(0,str(OLD))
from replay_search import reconstruct

if __name__=='__main__':
    out=[]
    for c in reconstruct():
        out.append(check(c))
        if len(out)%32==0:print(len(out),min(i['rotation'] for i in out),flush=True)
    (HERE/'cpu_archive.json').write_text(json.dumps(out))
    print('final',len(out),min((i['rotation'],i['name']) for i in out),flush=True)
