"""Package both exact conditional-rule obstructions."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED

here=Path(__file__).resolve().parent
prior=here.parents[2]/'joint-certificates/qutrit-moments'
with ZipFile(here/'verify_gram_ceiling.pyz','w',ZIP_DEFLATED) as z:
    for name in ['ceiling.py','check.py']:
        z.write(prior/name,name)
    for name in ['verify.py','cuts.json','reassign_cuts.json','deleted.py','deleted_tuple.json','reweighted_tuple.json']:
        z.write(here/name,name)
    z.write(here.parent/'verify.py','fixed_tools.py')
    z.writestr('star_base.py','from check import parameters, STAR\n')
    z.writestr('__main__.py',
        "import json,sys,zipfile\nfrom verify import run\nfrom deleted import run as deleted\n"
        "assert __debug__\nwith zipfile.ZipFile(sys.argv[0]) as store:\n"
        "    run(json.loads(store.read('cuts.json')),json.loads(store.read('reassign_cuts.json')))\n"
        "    deleted(json.loads(store.read('deleted_tuple.json')))\n"
        "    deleted(json.loads(store.read('reweighted_tuple.json')), True)\n")
