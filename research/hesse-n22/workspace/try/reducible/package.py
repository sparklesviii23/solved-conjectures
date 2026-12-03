"""Bundle the proof checker and its integer proposals for isolated replay."""
from pathlib import Path
from zipfile import ZipFile
root=Path(__file__).resolve().parent
with ZipFile(root/'verify_reducible.pyz','w') as z:
    z.write(root/'verify.py','__main__.py')
    for name in ('edges.gz','double_edges.gz','double_repair.json','double_planar.json'):
        z.write(root/name,name)
