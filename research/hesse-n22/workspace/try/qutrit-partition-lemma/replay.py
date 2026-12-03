"""Entry point for the self-contained exact certificate replay."""
from pathlib import Path
from zipfile import ZipFile
import gzip
import json
import sys

def main():
    if not __debug__:
        raise RuntimeError('Run without -O so all exact arithmetic assertions are active.')
    import verify_sic
    import verify_rational
    import exact_weyl
    import verify_explicit
    import verify_triple_specific
    import verify_metric
    from weighted import verify_weighted
    import verify_plane
    import verify_lift
    if len(sys.argv)>1:
        if len(sys.argv)!=3 or sys.argv[1]!='--frame-certificate':
            raise SystemExit('Use --frame-certificate FILE.json.gz or omit arguments.')
        data=json.loads(gzip.decompress(Path(sys.argv[2]).read_bytes()))
        if 'rays' not in data:
            raise ValueError('An external certificate must include its exact frame.')
        verify_rational.verify(data)
        return

    with ZipFile(sys.argv[0]) as bundle:
        def fixture(name):
            return json.loads(gzip.decompress(bundle.read(name)))
        verify_sic.verify()
        verify_rational.verify(fixture('rational.json.gz'))
        bounds=exact_weyl.verify_weyl(fixture('exact_weyl.json.gz'))
        for law,(lo,hi,rank) in bounds.items():
            print(f'  Full-spark Weyl certificate ({law}): [{lo}, {hi}), affine witness rank {rank}.')
    verify_explicit.verify()
    verify_triple_specific.verify()
    verify_metric.verify()
    verify_weighted.verify()
    verify_plane.verify()
    verify_lift.verify()
    print('All partition lemma replays passed.')

if __name__=='__main__':main()
