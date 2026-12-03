"""Use the inherited numerical fitter to propose rational 0.725 continuation tables."""
import argparse
import importlib.util
from pathlib import Path
from fractions import Fraction as F
import json
import math
import sys
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
old = here.parents[1]/"qutrit-star-joint-0715"
sys.path[:0] = [str(old), str(old/"joint")]
from joint.inherited import inherited
from bands.continuation import candidate

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("left",type=F)
    parser.add_argument("right",type=F)
    parser.add_argument("warm",type=Path)
    parser.add_argument("--grid",type=int,default=260)
    parser.add_argument("--row-floor",type=float,default=.000006)
    parser.add_argument("--pair-floor",type=float,default=.000022)
    parser.add_argument("--perturb",type=float,default=.24)
    parser.add_argument("--normal",action="store_true")
    args=parser.parse_args()
    warm=json.loads(args.warm.read_text())
    args.p_cells,args.s_cells=len(warm['P'])-1,len(warm['S'])-1
    args.p_power=round(math.log(3*warm['P'][1])/math.log(1/args.p_cells),4)
    args.s_power=round(math.log(math.log(warm['S'][1]/warm['S'][0])/math.log(warm['S'][-1]/warm['S'][0]))/math.log(1/args.s_cells),4)
    args.visibility=F(29,40);args.monotonic=False;args.curvature=True;args.count_limit=3500
    path=here.parents[1]/"qutrit-moment-profile/coupling/repair_high.py"
    spec=importlib.util.spec_from_file_location("proposal",path)
    module=importlib.util.module_from_spec(spec)
    source=path.read_text().replace('"limit=row_floor")','"if it==0:limit=row_floor")')
    if args.normal:
        from bands.normal_sampling import add_normal_faces
        module.add_normal_faces=add_normal_faces
        source=source.replace("source = archived.read_text()", "source = add_normal_faces(archived.read_text())")
    exec(compile(source,str(path),"exec"),module.__dict__)
    module.HERE=here
    def accept(proposal,left):
        from bands.band_checker import verify_profile
        fit=json.loads(proposal.read_text())
        for pad in (0,1,2,4,8,12):
            table=candidate(module.convert(fit,F(pad,10**6),lo=left),left,args.right,pinched=True,local=True)
            table['normal']=args.normal
            try:
                result=verify_profile(table)
            except (AssertionError,ArithmeticError,KeyError) as error:
                print('rejected',pad,str(error)[:240],flush=True)
                continue
            dest=here/'cert';dest.mkdir(exist_ok=True)
            (dest/(proposal.stem+'.json')).write_text(json.dumps(table,separators=(',',':'))+'\n')
            print('accepted',result,flush=True)
            return
    rows={tuple(node):warm['coefs'][5*i:5*i+5] for i,node in enumerate(warm['nodes'])}
    original=tuple(rows)
    for i in range(args.p_cells+1):
        for j in range(args.s_cells+1):
            if (i,j) not in rows:
                nearest=min(original,key=lambda pair:(pair[0]-i)**2+(pair[1]-j)**2)
                rows[i,j]=rows[nearest]
    warm['nodes']=list(rows);warm['coefs']=[k for row in rows.values() for k in row]+warm['coefs'][-3:]
    with TemporaryDirectory() as tmp, inherited():
        args.warm=Path(tmp)/'warm.json';args.warm.write_text(json.dumps(warm))
        module.accept=accept
        module.fit(args)

if __name__=='__main__':
    main()
