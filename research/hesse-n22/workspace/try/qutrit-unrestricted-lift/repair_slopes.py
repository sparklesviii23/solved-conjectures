"""Measure deficient edges exactly, then propose offsets on their incident nodes."""
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
from pathlib import Path
from zipfile import ZipFile
import json,sys
from check_bands import ARCHIVE,HERE,selected,lift

def repair(arg):
    name,level=arg
    sys.path.insert(0,str(ARCHIVE))
    with ZipFile(ARCHIVE) as z:
        s=z.read('slope.py').decode()
        data=lift(json.loads(z.read(name)),level)
    # Search works at the original coefficient values. A nonnegative offset
    # preserves every successful pair; track a sufficient value for each other.
    exc='raise ArithmeticError(f"pair {n},{m} interval {tuple(map(float,bounds))} y={y}, z={z}")'
    assert s.count(exc)==1
    obligations={}
    def record(n,m,poly,cost,bounds):
        import slope
        def ok(amount):
            q=list(poly);q[0]+=F(amount,data['scale'])
            return slope.check_polar(tuple(q),cost,bounds)
        key=(n,m);lo=obligations.get(key,0)
        if ok(lo):return
        hi=max(10000,lo*2)
        while not ok(hi):hi*=2
        for _ in range(7):
            mid=(lo+hi)//2
            if ok(mid):hi=mid
            else:lo=mid
        obligations[key]=hi+10
    env={'__name__':'slope','record':record}
    exec(compile(s.replace(exc,'record(n,m,poly,cost,bounds)').replace('Verified unrestricted trace-slope polar','Diagnostic pair scan on'),'trial','exec'),env)
    env['verify'](data)
    rows={'__name__':'slope'}
    exec(compile(s.split('    count=0\n')[0],'rows','exec'),rows)
    nodes={tuple(n):k for k,n in enumerate(data['nodes'])}
    orig=[r[0] for r in data['values']]
    # Only pay for deficient vertices; distribute among endpoints in
    # proportion to independently measured incident row capacity.
    def good(vec):
        for r,v,o in zip(data['values'],vec,orig): r[0]=o-v
        try: rows['verify'](data)
        except (AssertionError,ArithmeticError):return False
        return True
    offsets=[0]*len(nodes)
    keys={n for pair in obligations for n in pair}
    maxcap={}
    for n in keys:
        # Only incident cells enter this one-variable capacity check.
        i,j=n
        def capcells(v,ml,P,S):
            import pairs
            return ((a,b) for a,b in pairs.required_cells(v,ml,P,S) if a<=i<=a+1 and b<=j<=b+1)
        rows['required_cells']=capcells
        lo,hi=0,data['scale']//10
        vec=[0]*len(nodes)
        for _ in range(18):
            mid=(lo+hi+1)//2;vec[nodes[n]]=mid
            if good(vec):lo=mid
            else:hi=mid-1
        maxcap[n]=lo
    import pairs
    rows['required_cells']=pairs.required_cells
    for (n,m),needed in obligations.items():
        k,l=nodes[n],nodes[m]
        if k==l:
            offsets[k]=max(offsets[k],(needed+1)//2)
        else:
            x=maxcap[n];y=maxcap[m];a=(needed*x)//(x+y) if x+y else needed//2
            offsets[k]=max(offsets[k],a);offsets[l]=max(offsets[l],needed-a)
    success=good(offsets)
    print('Edge repair',name,'rows',success,'deficient pairs',len(obligations),flush=True)
    return name,offsets,success,len(obligations)
if __name__=='__main__':
    level=F(sys.argv[1])
    with ProcessPoolExecutor(max_workers=2) as pool:
        out=list(pool.map(repair,[(n,level) for n in selected() if n.startswith('slope/')]))
    (HERE/('repair-'+str(level.numerator)+'.json')).write_text(json.dumps(out))
