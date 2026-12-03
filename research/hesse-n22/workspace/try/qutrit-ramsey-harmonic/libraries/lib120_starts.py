import sys; sys.argv=['x','10','120']
import numpy as np
from lib120 import *
for s in range(8):
    ok=[start(s,k) is not None for k in range(5)]
    x=next((start(s,k) for k in range(50) if start(s,k) is not None),None)
    print(s,KINDS[s],ok, None if x is None else round(f(x),5))
