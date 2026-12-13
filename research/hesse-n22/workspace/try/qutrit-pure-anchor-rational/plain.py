"""Independent list arithmetic for every Bernstein subdivision and sign test."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import nets
from nets import F,split
assert __debug__
def inspect(code):
    if type(code)==int:
        return {code},[(code,1)]
    if isinstance(code[0],list):
        assert all(type(k)==int and k>0 for _,k in code)
        return {i for i,k in code},code
    j,a,b=code
    assert j in range(4)
    x,y=inspect(a),inspect(b)
    return x[0]|y[0],(j,x,y)
def raw(data,D):
    _,p=data
    if isinstance(p,list):
        s=[k for i,k in p]
        h=min(sum(w*v for w,v in zip(s,row)) for row in zip(*(D[i]for i,k in p)))
        assert h>=int(0 not in data[0])
        return 1,1,h
    j,a,b=p
    G={i:split(D[i],j)for i in data[0]}
    u,v,m=raw(a,{i:G[i][0]for i in a[0]})
    w,x,n=raw(b,{i:G[i][1]for i in b[0]})
    return u+w+1,v+x,min(m,n)
if __name__=="__main__":
    target,tree=json.loads(Path(sys.argv[1]).read_text())
    assert F(target)==F('.00357936792488')
    Y=nets.net(F(target))
    print("nodes, leaves, minimum raw control",raw(inspect(tree),Y))
    print("PASS")
