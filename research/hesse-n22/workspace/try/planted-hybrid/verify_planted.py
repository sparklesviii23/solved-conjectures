"""Run from an empty directory with python3 -IS /path/to/verify_planted.pyz."""
from fractions import Fraction as F
from check_frames import check
from trace_split import check as switch
from theorems import check as theory
import json,sys,zipfile
if not __debug__:raise RuntimeError('Enable assertions')
def run():
    from verify_repair import universal
    universal()
    for d,old in ((3,F('.67049720725564')),(4,F('.56097357054768'))):
        v=switch(d);h=v-F(1,10**12);weight=(v-h)/(d-1+v)
        assert weight>0 and h>old
        assert (1-h/v)/d==weight*(1/v+(1-1/v)/d)
        print('New gain',d,v-old,'positive polar mass at',h,weight)
    theory()
    with zipfile.ZipFile(sys.argv[0]) as z:keys=sorted(k[:-3] for k in z.namelist() if k.endswith('.gz'))
    assert len(keys)==52
    assert all(f'walk-{d}-{n}' in keys for d in (3,4) for n in range(d+1,d*d+1))
    floor={};rows={};dimensions={}
    for k in keys:
        a=check(k);rows[k]=a
        with zipfile.ZipFile(sys.argv[0]) as z:
            import gzip
            d=len(json.loads(gzip.decompress(z.read(k+'.gz')))['frame'][0][0])
        dimensions[k]=d
        for m,(lo,hi) in a.items():
            assert lo<=hi and (m!='union' or lo>({3:750000,4:650000}[d]))
            if (d,m) not in floor:floor[d,m]=[lo,hi]
            else:floor[d,m]=[min(lo,floor[d,m][0]),min(hi,floor[d,m][1])]
        print(k,json.dumps(a),flush=True)
    for d,mode,attainers in ((3,'plant',{'hesse'}),(3,'union',{'tet','axial-3-500'}),
                             (4,'plant',{'sicsic'}),(4,'union',{'flaghesse'})):
        ub=floor[d,mode][1]
        assert all(rows[k][mode][0]>ub for k in rows if dimensions[k]==d and k not in attainers)
        assert all(rows[k][mode][1]<=ub+1 for k in attainers)
    print('Finite floors in millionths',floor)
if __name__=='__main__':run()
