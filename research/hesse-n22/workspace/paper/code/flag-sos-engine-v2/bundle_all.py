"""Build a portable archive of the exact v2 proof and relaxation replays."""
import json
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
root=Path(__file__).resolve().parent
certs=['certificate_v2.json','certificate_polynomial_free.json','certificate_weight_branches.json.gz']
for path in sorted(root.glob('primal_certificate*')):
    if path.suffix=='.json':
        certs.append(path.name)
duals=[str(path.relative_to(root)) for path in sorted(root.glob('runs*/dual_*.json'))]
names=['replay_progression.py','exact_progression.json',*duals,'verify_flag_sos_v2.py','model_v2.py','legacy_model.py',
       'verify_recovery_v2.pyz','verify_pseudo_hesse.pyz',*certs]
with ZipFile(root/'verify_all_v2.pyz','w',compression=ZIP_DEFLATED) as archive:
    for name in names:archive.write(root/name,name)
    archive.writestr('__main__.py','''import subprocess,sys,tempfile,zipfile
from pathlib import Path
if not __debug__:raise RuntimeError('assertions required')
with tempfile.TemporaryDirectory() as folder, zipfile.ZipFile(sys.argv[0]) as z:
    folder=Path(folder)
    paths='''+repr(names)+'''
    for name in paths:
        target=folder/name
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(z.read(name))
    expected=(folder/'exact_progression.json').read_bytes()
    subprocess.run([sys.executable,'-IS',str(folder/'replay_progression.py')],check=True,cwd=folder)
    assert (folder/'exact_progression.json').read_bytes()==expected
    for name in ['verify_recovery_v2.pyz','verify_pseudo_hesse.pyz']:
        subprocess.run([sys.executable,'-IS',str(folder/name)],check=True,cwd=folder)
    for name in '''+repr(certs)+''':
        subprocess.run([sys.executable,'-IS',str(folder/'verify_flag_sos_v2.py'),str(folder/name)],check=True,cwd=folder)
print('[VERIFIED] All included v2 certificates replayed')
''')
