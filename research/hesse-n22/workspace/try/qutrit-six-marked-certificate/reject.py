"""Negative control. Check why the uncorrected 0.68 to 0.72 fit is insufficient."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
try:replay.verify('band1.json.gz')
except AssertionError as e:
    assert e.__traceback__.tb_next.tb_frame.f_code==replay.verify.__code__
    assert e.__traceback__.tb_next.tb_frame.f_locals['gap']<0
    print('PASS rejected the uncorrected candidate on the residual bound')
else:raise ArithmeticError('Expected rejection')
