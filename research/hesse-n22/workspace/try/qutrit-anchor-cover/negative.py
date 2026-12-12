"""Reproduce the rejection of the first last rectangle."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
from row import *
root=replay.ROOT
rec=json.loads((root/'first.json').read_text())[-1]
try:check_row(load(root/rec['file']),rec)
except AssertionError:print('rejected initial final rectangle')
else:raise AssertionError
