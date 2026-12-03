"""Assemble the zero-dependency replay using only the listed source and data files."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
here=Path(__file__).resolve().parent
files={
    'replay.py':'__main__.py',
    'sic/verify_rational.py':'verify_rational.py',
    'sic/verify_sic.py':'verify_sic.py',
    'sic/rational.json.gz':'rational.json.gz',
    'search/exact_weyl.py':'exact_weyl.py',
    'search/exact_weyl.json.gz':'exact_weyl.json.gz',
    'explicit/verify_explicit.py':'verify_explicit.py',
    'explicit/mixed-obstruction.json':'mixed-obstruction.json',
    'explicit/verify_triple_specific.py':'verify_triple_specific.py',
    'explicit/triple-specific.json.gz':'triple-specific.json.gz',
    'metric/verify_metric.py':'verify_metric.py',
    'metric/metric-certificate.json.gz':'metric-certificate.json.gz',
    '../qutrit-clock-84-test/cert/verify_primal.py':'archived_clock_primal.py',
    'weighted/verify_weighted.py':'weighted/verify_weighted.py',
    'weighted/weighted_data.json.gz':'weighted/weighted_data.json.gz',
    'reducible/verify_plane.py':'verify_plane.py',
    'lift/verify_lift.py':'verify_lift.py',
}
def build():
    with ZipFile(here/'verify_partition_lemma.pyz','w',compression=ZIP_DEFLATED) as out:
        out.writestr('weighted/__init__.py','')
        for src,dest in files.items():
            out.write(here/src,dest)
if __name__=='__main__':build()
