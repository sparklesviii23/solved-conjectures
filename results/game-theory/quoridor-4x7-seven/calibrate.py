"""Run seven pinned controls with both the producer and a direct grid implementation."""
import os, subprocess, tempfile
from pathlib import Path
if not __debug__: raise RuntimeError('Run without -O')
os.chdir(Path(__file__).resolve().parent)
cases=[(2,3,0,'Player2'),(2,3,1,'Player1'),(4,3,0,'Player2'),(4,3,3,'Player1'),
       (4,7,2,'Player1'),(4,7,3,'Player2'),(8,3,3,'Draw')]
with tempfile.TemporaryDirectory() as work:
    tmp=Path(work)
    def build(src,exe,*flags):
        subprocess.run([os.environ.get('CLANGXX','clang++'),'-O3','-std=c++17','-pthread','-Wno-psabi',*flags,src,'-o',exe],check=True)
    # The original producer stores P1 winning sets on both sides to move.
    # Reverse rows and exchange roles at the symmetric root to read P2's win.
    code=Path('solve.cpp').read_text()
    assert code.count('release(child,0);')==1
    code=code.replace('release(child,0);',r'''
 int x=W/2, y=R+x;
 bool p=root.A[x][y]&bit(stock), q=root.B[x][y]&bit(stock);
 assert(!p||!q);
 puts(p?"Player1":q?"Player2":"Draw");
 release(child,0);''')
    (tmp/'producer.cpp').write_text(code)
    build('calibrate.cpp',tmp/'direct')
    subprocess.run([tmp/'direct'],check=True)
    print('Width Height Stock Expected Producer Direct',flush=True)
    for w,h,k,label in cases:
        exe=tmp/f'producer{w}x{h}'
        if not exe.exists():
            build(tmp/'producer.cpp',exe,f'-DWIDTH={w}',f'-DHEIGHT={h}')
        p=subprocess.check_output([exe,str(k),'2',tmp],text=True).splitlines()[-1]
        q=subprocess.check_output([tmp/'direct',str(w),str(h),str(k)],text=True).strip()
        print(w,h,k,label,p,q,flush=True)
        assert label==p==q
    print('All seven outcomes reproduced.')
