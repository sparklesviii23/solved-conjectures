"""Trade positive single-row slack for stronger pair inequalities via a table offset."""
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
from fractions import Fraction as F
import json
import sys
from zipfile import ZipFile
from check_bands import ARCHIVE,HERE,METHODS,selected,lift

def padding(task):
    name,level,shift_trace=task
    sys.path.insert(0,str(ARCHIVE))
    with ZipFile(ARCHIVE) as archive:
        data=lift(json.loads(archive.read(name)),level,shift_trace)
        method=METHODS[name.split('/')[0]]
        code=archive.read(method+'.py').decode()
    assert code.count('    count=0\n')==1
    ns={'__name__':method}
    exec(compile(code.replace('    count=0\n','    return\n    count=0\n'),method,'exec'),ns)
    def rows_ok(amount):
        trial=deepcopy(data)
        for row in trial['values']:
            row[0]-=amount
        try:
            ns['verify'](trial)
        except (ArithmeticError,AssertionError,KeyError):
            return False
        return True
    assert rows_ok(0)
    lo,hi=0,data['scale']//1000
    # A coarse integer search suffices. Only full archived checkers certify the choice.
    for _ in range(13):
        mid=(lo+hi+1)//2
        if rows_ok(mid):lo=mid
        else:hi=mid-1
    return name,lo
if __name__=='__main__':
    target=F(sys.argv[1])
    with ProcessPoolExecutor(max_workers=6) as pool:
        amounts=dict(pool.map(padding,[(n,target,len(sys.argv)>3) for n in selected()]))
    (HERE/sys.argv[2]).write_text(json.dumps({'target':str(target),'shift_trace':len(sys.argv)>3,'shifts':amounts},indent=2)+'\n')
    for n,val in amounts.items(): print(n,val)
