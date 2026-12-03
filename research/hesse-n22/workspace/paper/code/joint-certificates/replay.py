"""Run all arithmetic checks for the simultaneous-certificate attack."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json
import sys

CHECKS=(
    ('one-survivor/verify.py',),
    ('qutrit-moments/verify_star_simulators.pyz',),
    ('qutrit-structure/verify_ternary.py',),
    ('prior/check_qutrit.py','qutrit-structure/ternary_upper.json'),
    ('refinements/verify_refinements.py',),
    ('ququart/verify_two_blocks.pyz',),
    ('ququart/verify_spin.py',),
    ('qutrit-structure/verify_covariant_four.py',),
)

def main():
    with TemporaryDirectory() as tmp:
        dest=Path(tmp)/'content'
        with ZipFile(sys.argv[0]) as z:
            z.extractall(dest)
        ternary=json.loads((dest/'qutrit-structure/ternary_upper.json').read_text())
        assert len(ternary['costs'])==4 and ternary['costs'][0]==ternary['costs'][3]
        cwd=Path(tmp)/'empty'
        cwd.mkdir()
        for names in CHECKS:
            command=[sys.executable,'-ISB',*(str(dest/name) for name in names)]
            run(command,cwd=cwd,check=True)
        print('All included checks passed. The two unrestricted conjectures remain open.')

if __name__=='__main__':main()
