"""Package the independently checkable field. Discovery database and local checkpoints are trusted only for discovery."""
from adapt import *
import struct,gzip,lzma
def extract(src,base=None):
    with open(where/(src+".pkl"),"rb")as f:hist,tasks,news=pickle.load(f)
    assert not tasks and not news and all(not b for p,s,b in hist)
    ok=set((i,b)for p,s,bad in hist for i,b in p)
    split={(i,b):k for p,s,bad in hist for i,b,k in s}
    allkeys=sorted({k for i,b in ok for k in boxkeys(i,b)})
    roots=sorted((i,b)for i,b in hist[0][0])+sorted((i,b)for i,b,k in hist[0][1])
    roots.sort()
    full=sorted(start(8)) if base is None else list(base)
    def tree(i,b):
        if (i,b)in ok:
            ok.remove((i,b))
            return 0
        k=split.pop((i,b))
        return [k]+[tree(i,a)for a in children(b,k)]
    data=[[full.index((i,b)),tree(i,b)]for i,b in roots]
    assert not ok and not split
    return data,allkeys
def write(node):
    directory,n,k=node
    db=connect()
    buf=bytearray()
    for a in k:
        v=get(db,a)
        assert v is not None
        buf.extend(struct.pack('<5i',*a));buf.extend(v.tobytes())
    name="vertices%03d.xz"%n
    compressed=lzma.compress(buf,preset=1)
    (directory/name).write_bytes(compressed)
    print("piece",n,len(k),len(compressed),flush=True)
    return len(k)
def produce(src,base=None):
    d=where/src
    d.mkdir(exist_ok=True)
    t0=time.perf_counter()
    data,allkeys=extract(src,base)
    m=10000
    jobs=[(d,i//m,allkeys[i:i+m])for i in range(0,len(allkeys),m)]
    with ProcessPoolExecutor(max_workers=3)as ex:counts=list(ex.map(write,jobs))
    with gzip.GzipFile(filename=d/"tree.json.gz",mode="wb",mtime=0)as f:
        f.write(json.dumps([data,counts],separators=(',',':')).encode("ascii"))
    print(src,"root cells",len(data),"unique vertices",sum(counts),"seconds",time.perf_counter()-t0)
if __name__=="__main__":produce(sys.argv[1])
