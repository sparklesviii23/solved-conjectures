"""Assemble the isolated replay artifact from its individual certificates."""
from pathlib import Path
import zipfile

folder = Path(__file__).resolve().parent
sources = ('cpu_witness.pyz','fixed_flag.pyz','cpu_flag.pyz','uniform_trines.pyz',
           'fixed_hesse.pyz','uniform_verify.py','fixed_verify.pyz','verify_all.py')
with zipfile.ZipFile(folder/'verify_rotations.pyz','w') as archive:
    for name in sources:
        entry = zipfile.ZipInfo('__main__.py' if name == 'verify_all.py' else name, (2020,1,1,0,0,0))
        archive.writestr(entry,(folder/name).read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
