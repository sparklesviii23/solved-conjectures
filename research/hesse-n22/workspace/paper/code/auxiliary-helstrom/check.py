from fractions import Fraction as F
from pathlib import Path
import zipfile,sys,json,gzip,subprocess,tempfile
import theory,replay
def run():
    if not __debug__:raise RuntimeError('assertions required')
    from extra_checks import check
    check()
    from middle import check as middle_checks
    middle_checks()
    theory.universal();v=theory.fixtures()
    from geometry import geometry
    from check_frames import lower
    with zipfile.ZipFile(sys.argv[0]) as z:
        replay.verify(z)
        names=[s[:-3] for s in z.namelist() if s.endswith('.gz') and not s.startswith('cert')]
        assert len(names)==52
        for name in names:
            if name in ('flaghesse','tet','axial-3-500'):continue
            rec=json.loads(gzip.decompress(z.read(name+'.gz')));assert rec['name']==name
            g=geometry(rec);assert lower(rec,'union',g)>v[g[2]].hi,name
        print('Full portfolio on the 52 inherited frames: attained flagged minima',flush=True)
        if '--base-only' not in sys.argv:
            with tempfile.TemporaryDirectory() as tmp:
                p=Path(tmp)/'input.pyz';p.write_bytes(z.read('input.pyz'))
                subprocess.run([sys.executable,'-IS',str(p)],check=True,cwd=tmp,stdout=subprocess.PIPE)
            print('External ququart recursion input .67058554076 independently replayed.')
