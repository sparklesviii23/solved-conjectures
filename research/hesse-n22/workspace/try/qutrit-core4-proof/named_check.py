import numpy as np
from core import *
for nm, c, R in named():
    print(nm, " ".join("%s %.6f" % (k, rv(c, R, k)) for k in ("Core-4", "Ab:1", "Aa:0.845", "Ae")))
