"""Run the included exact arithmetic checks with isolated standard-library Python."""
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

CHECKS = (
    'prior/verify_threshold.py',
    'prior/verify_qutrit_moments.py',
    'anisotropy/verify_pole.py',
    'verify_four_pure.py',
    'weights/verify_weights.py',
    'ququart/verify_tilt.py',
    'ququart/check_flag_offsets.py',
    'ququart/check_generic.py',
    'strict-gap/check_qutrit.py',
)

def replay():
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        extracted = work/'package'
        with ZipFile(sys.argv[0]) as archive:
            archive.extractall(extracted)
        cwd = work/'empty'
        cwd.mkdir()
        for name in CHECKS:
            run([sys.executable,'-ISB',str(extracted/name)],cwd=cwd,check=True)
        print('All included checks passed. Both unrestricted conjectures remain open.')


if __name__=='__main__':
    replay()
