"""Reevaluate the same integer projective tests at a rational target."""
import runpy,sys
from fractions import Fraction
from pathlib import Path
src=Path(__file__).resolve().parent.parent/'qutrit-residual-compression'
m=runpy.run_path(str(src/'replay.py'))
c=m['read'](sys.argv[2] if len(sys.argv)>2 else src/'v763.gz')
c['v']=str(Fraction(sys.argv[1]))
m['Proof'](c).run()
