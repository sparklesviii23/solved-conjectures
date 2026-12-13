from fast import *
from concurrent.futures import ProcessPoolExecutor
import os,zlib,sqlite3
from pathlib import Path
where=Path(os.environ.get("N22DIR","."))
dbpath=where/"cache.sqlite"
Q=2**16
def key(i,p):
    return ((i+1)//2,*(round(Q*v)for v in p))
def pnt(k):return (2*k[0]-1,tuple(float(v)/Q for v in k[1:]))
def search(k):
    try:
        sign,pt=pnt(k);d,z=vertex(sign,pt)
        return k,round(d*1.e9),zlib.compress(np.array(z,dtype='<i8').tobytes(),2)
    except Exception as e:
        print("failed",k,repr(e),flush=True)
        return k,-1000000,None
def connect():
    db=sqlite3.connect(dbpath,timeout=60)
    db.execute("pragma journal_mode=WAL")
    db.execute("create table if not exists vertices (s int,a int,b int,c int,t int,m int,z blob, primary key(s,a,b,c,t)) without rowid")
    db.commit()
    return db
def keys(db):return set(db.execute("select s,a,b,c,t from vertices"))
def decodez(b):return np.frombuffer(zlib.decompress(b),dtype="<i8")
def get(db,k):
    b=db.execute("select z from vertices where s=? and a=? and b=? and c=? and t=?",k).fetchone()
    if b is None:return
    return decodez(b[0])
def add(db,ex,points,n0=0):
    t0=time.perf_counter();low=np.inf
    count=bad=0;data=[]
    for k,d,b in ex.map(search,points,chunksize=5):
        count+=1
        if b is not None:
            data.append((*k,d,b));low=min(low,d)
        else:bad+=1
        if len(data)>=70:
            db.executemany("insert or ignore into vertices values(?,?,?,?,?,?,?)",data);db.commit();data=[]
        if count%250==0:print("seen",n0+count,"weak",bad,"least",low,"seconds",round(time.perf_counter()-t0,3),flush=True)
    db.executemany("insert or ignore into vertices values(?,?,?,?,?,?,?)",data);db.commit()
    print("finished",count,"weak",bad,"least",low,"seconds",round(time.perf_counter()-t0,3),flush=True)
def points(n):
    k=set()
    for i in [1,-1]:
        k.update(key(i,(a/(2*n),b/(2*n),c/n,t/n))for a,b,c,t in product(range(n+1),repeat=4)if a<=b+1)
    return k
if __name__=="__main__":
    db=connect()
    with ProcessPoolExecutor(max_workers=6)as ex:
        for n in [4,8]:
            fresh=sorted(points(n)-keys(db))
            print(n,len(fresh),flush=True)
            add(db,ex,fresh)
