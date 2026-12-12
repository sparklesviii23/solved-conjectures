"""Extract a six-slot cost dual at the Hesse visibility."""
import os,sys
import spherical,fit,pool,sdp,solver,quartic,moment3
from moment3 import *
import recover
def run():
    os.environ.setdefault('UNIT','2')
    os.environ.setdefault('MINORS','1')
    os.environ.setdefault('Q','2')
    recover.record(fit.wt)
    inc=int(os.getenv("INC",0))
    if inc:
        import importlib.util
        spec=importlib.util.spec_from_file_location('moments_joint','../qutrit-six-joint-moments/joint.py')
        joint=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(joint)
        moment3.generate=quartic.generate=fit.extra.generate=joint.generate6
    engine=pool.setup()
    assert solver is fit.solver
    if os.getenv("H") or os.getenv("J"):
        import importlib.util
        spec=importlib.util.spec_from_file_location('moments_joint','../qutrit-six-joint-moments/joint.py')
        joint=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(joint)
        os.environ.setdefault('H','0')
        os.environ.setdefault('J','0')
        quartic.gram=joint.upper
    engine.fit(int(sys.argv[1]),inc,float(os.getenv("VIS",".79313")),float(os.getenv('M','.08')),*map(int,sys.argv[2:5]))
if __name__=='__main__':run()
