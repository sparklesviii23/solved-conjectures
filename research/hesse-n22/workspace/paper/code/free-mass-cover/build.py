"""Build the two standalone verification archives from checked source and data."""
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parent
recovery_main = """import json, sys
from zipfile import ZipFile
from verify import check_bands, check_data, check_low_trace, check_hesse_average
if not __debug__:
    raise RuntimeError("Enable assertions")
with ZipFile(sys.argv[0]) as archive:
    for i, size in enumerate((6,7,8,9)):
        data=json.loads(archive.read(f"n{size}.json"))
        assert data.get("count",9)==size
        check_data(data,replay_base=(i==0))
    check_bands(json.loads(archive.read("bands.json")))
    check_low_trace()
    check_hesse_average()
"""
work = root / "recovery"
with ZipFile(work / "verify_recovery.pyz","w",ZIP_DEFLATED) as z:
    z.writestr("__main__.py",recovery_main)
    z.write(root.parent/"joint-certificates/qutrit-moments/check.py","star_certificate.py")
    for name in ["verify.py","bands.json",*(f"n{n}.json" for n in (6,7,8,9))]:
        z.write(work/name,name)

bundles = [
    "recovery/verify_recovery.pyz",
    "recovery/conditional-pair/verify_conditional_pair.pyz",
    "ladder/normalized-polar/verify_polar_extension.pyz",
    "fixedframe/verify_fixed_frame.pyz",
    "fixedframe/gram/verify_gram_ceiling.pyz",
    "support/verify_tetra.pyz",
    "fixedframe/polar/verify_true_polar.py",
    "ququart/verify_ququart.pyz",
    "ququart/verify_spare.pyz",
    "ququart/transfer/verify_transfer.pyz",
    "support/verify_corank_one.pyz",
    "support/verify_ternary.py",
    "ladder/verify_ladder_results.pyz",
]
assets=["support/ternary_nodes.json"]
driver = """from pathlib import Path
import subprocess, sys, tempfile
from zipfile import ZipFile
if not __debug__:
    raise RuntimeError("Enable assertions")
stages = STAGES
with tempfile.TemporaryDirectory() as work, ZipFile(sys.argv[0]) as archive:
    folder = Path(work)
    run = folder / 'empty'
    run.mkdir()
    for name in stages + ASSETS:
        path = folder / name
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_bytes(archive.read(name))
    for name in stages:
        print(f'Checking {name}',flush=True)
        subprocess.run([sys.executable, '-ISB', str(folder/name)],cwd=run,check=True)
print('All free-mass certificates passed.')
""".replace("STAGES",repr(bundles)).replace("ASSETS",repr(assets))
with ZipFile(root/"verify_free_mass_cover.pyz","w",ZIP_DEFLATED) as z:
    z.writestr("__main__.py",driver)
    for name in bundles+assets:
        if name=="support/verify_tetra.pyz":
            buffer=BytesIO()
            with ZipFile(buffer,"w",ZIP_DEFLATED) as support:
                support.write(root.parent/"master_ladder.py","master_ladder.py")
                support.writestr("__main__.py","from master_ladder import check_tetra\nif not __debug__: raise RuntimeError('Enable assertions.')\ncheck_tetra()\n")
            z.writestr(name,buffer.getvalue())
        elif name=="support/verify_corank_one.pyz":
            buffer=BytesIO()
            with ZipFile(buffer,"w",ZIP_DEFLATED) as support:
                original=root.parent/"low-outcome"
                support.write(original/"__main__.py","corank.py")
                for source in ["gram.py","extra.py","nodes3.json.gz"]:
                    support.write(original/source,source)
                support.writestr("__main__.py","from corank import verify_cover\nverify_cover(3)\n")
            z.writestr(name,buffer.getvalue())
        elif name in ("support/verify_ternary.py","support/ternary_nodes.json"):
            z.write(root.parent/"joint-certificates/qutrit-structure"/Path(name).name,name)
        else:
            z.write(root/name,name)
