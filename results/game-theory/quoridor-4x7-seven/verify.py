"""Check the supplied strategy. With --full, also regenerate it from scratch."""
import zipfile
import argparse, filecmp, os, subprocess, tempfile
from pathlib import Path
if not __debug__: raise RuntimeError('Run without -O')
os.chdir(Path(__file__).resolve().parent)
args=argparse.ArgumentParser(description=__doc__)
args.add_argument('--full',action='store_true',help='POSIX and Clang, about 13 GB of scratch space')
opt=args.parse_args()
with tempfile.TemporaryDirectory() as work:
    tmp=Path(work)
    def build(name,producer=False):
        src=name+'.cpp'
        flags=['-pthread','-Wno-psabi'] if producer else []
        compiler=os.environ.get('CLANGXX','clang++') if producer else os.environ.get('CXX','c++')
        subprocess.run([compiler,'-O3','-std=c++17',*flags,src,'-o',tmp/name],check=True)
        return tmp/name
    checker=build('check')
    data=tmp/'strategy.bin'
    with zipfile.ZipFile('strategy.zip') as archive:
        assert archive.namelist()==['strategy.bin']
        assert archive.getinfo('strategy.bin').file_size==39890534
        data.write_bytes(archive.read('strategy.bin'))
    actual=subprocess.check_output([checker,data])
    print(actual.decode(),end='',flush=True)
    assert actual==Path('check.txt').read_bytes()
    # Corrupted roots: false winning move, missing child and zero rank.
    for i,z in [(13,27),(13,28),(12,0)]:
        corrupt=bytearray(data.read_bytes())
        corrupt[i]=z
        (tmp/'bad.bin').write_bytes(corrupt)
        fail=subprocess.run([checker,tmp/'bad.bin'],capture_output=True)
        assert fail.returncode!=0
    print('Rejected three corruptions of the opening.',flush=True)
    if opt.full:
        solver=build('solve',True)
        extract=build('strategy',True)
        for k,result in enumerate([0,0,1,0]):
            log=subprocess.check_output([solver,str(k),'1',tmp],text=True)
            assert 'start column 2 win '+str(result)+' mask' in log
        print('Reproduced P1 win flags 0 0 1 0 with equal supplies 0 through 3.',flush=True)
        subprocess.run([solver,'7','3',tmp],check=True)
        subprocess.run([extract,'7',tmp,tmp/'new.bin'],check=True)
        assert filecmp.cmp(tmp/'new.bin',data,shallow=False)
        print('Regenerated the complete strategy byte for byte.')
