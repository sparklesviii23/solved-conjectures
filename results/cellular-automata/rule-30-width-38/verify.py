from pathlib import Path
import math,os,sys,subprocess,tempfile
if not __debug__:raise RuntimeError('Enable assertions')
os.chdir(Path(__file__).parent)
def count(n):
    return sum(1<<math.gcd(n,j) for j in range(n))//n
def brute(n):
    words=1<<n
    def step(v):
        return sum((30>>sum(((v>>((k+1-j)%n))&1)<<j for j in range(3))&1)<<k for k in range(n))
    marked=set()
    cycles=periodic=best=0
    for v in range(words):
        path={}
        while v not in marked:
            marked.add(v);path[v]=len(path);v=step(v)
        if v in path:
            k=len(path)-path[v]
            cycles+=1;periodic+=k;best=max(best,k)
    return cycles,periodic,best
def check(out,n,best):
    *cycles,last=out.strip().splitlines()
    tags=last.split()
    assert tags[::2]==['width','classes','deepest','labelled_cycles','periodic_words','maximum','witness']
    assert int(tags[1])==n and int(tags[3])==count(n)
    pairs=[]
    maxima=[]
    for row in cycles:
        label,q,m,L,x=row.split()
        q,m,L=int(q),int(m),int(L)
        assert label=='cycle' and 0<=int(x,16)<1<<n and n%m==L%q==(q*m)%L==0
        if L==best: maxima.append(int(x,16))
        pairs.append((q*m//L,q*m,L))
    a,b,c=zip(*pairs)
    t=(sum(a),sum(b),max(c))
    assert t==tuple(map(int,tags[7:12:2])) and t[2]==best
    assert int(tags[13],16) in maxima
    if n==38:
        assert len(pairs)==23 and t==(52,45970484,16180362)
        assert maxima==[0x63737e39f] and int(tags[5])==4437337
    if n<=14:assert t==brute(n)
    print(n,count(n),*t,flush=True)
prev=dict(tuple(map(int,l.split())) for l in open('previous.txt') if l.strip() and not l.startswith('#'))
assert set(prev)==set(range(1,37))
prev[38]=16180362
def compile_file(name,tmp,*args):
    exe=tmp+'/'+name
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',*args,name+'.cpp','-o',exe],check=True)
    return exe
full='--full' in sys.argv
with tempfile.TemporaryDirectory() as tmp:
    saved=Path('census38.txt').read_text()
    subprocess.run([compile_file('witness',tmp)],input=saved,text=True,check=True)
    print('width classes cycles periodic_words maximum')
    for n in list(range(6,29 if full else 15))+[38]:
        if n<38 or full:
            exe=compile_file('census',tmp,'-DWIDTH='+str(n))
            out=subprocess.check_output([exe],text=True,stderr=subprocess.DEVNULL)
            if n==38:assert out==saved
        else:out=saved
        check(out,n,prev[n])
print('Full census reproduced' if full else 'Cycle records and small widths verified')
