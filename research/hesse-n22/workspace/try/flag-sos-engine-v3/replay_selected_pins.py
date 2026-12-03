"""Project selected solver iterates onto all rational affine faces and check feasibility."""
from single_draw import *
for idx in map(int,sys.argv[1:] or (0,1,293)):
    path=root/'pinned_numeric'/f'case_{idx:03d}.json'
    data=json.loads(path.read_text(),parse_float=Decimal)
    rec=data['record'];v=F(rec['v']);mode=rec['mode'];box=[[F(x) for x in iv] for iv in rec['box']]
    model=build_model(v,mode,box)
    try:
        cert=project_primal(data,model,v,mode);check_primal(cert,model)
    except (VerificationError,AssertionError,ValueError) as exc:
        print(idx,exc);continue
    result=dict(format='flag-sos-v3-pinned-primal-1',v=rec['v'],mode=mode,box=rec['box'],certificate=cert)
    (root/f'pin_case_{idx:03d}.json').write_text(json.dumps(result,separators=(',',':')))
    print('verified',idx,flush=True)
