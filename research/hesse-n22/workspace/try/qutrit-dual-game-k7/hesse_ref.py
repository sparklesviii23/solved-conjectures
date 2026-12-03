import numpy as np, time
from lock import Lock, hesse
from kappa import kappa_star
from pullback import library_value
from lib56 import bases56
H = hesse()
for s in ([0,1,2,3,4,5,6,7], [1,2,3,4,5,6,7,8]):
    R = H[s]; t = time.time(); v = Lock(8).best(R, lo=0.5, hi=1.0, steps=16)[0]; dt = time.time() - t
    print("Hesse 8-subset", s, "kappa* %.4f unrestricted %.5f (%.1fs) | 84 bases %.5f | 56 polar %.5f" % (kappa_star(R)[0], v, dt, library_value(R, bases56(R)), library_value(R, bases56(R, pairs=False))))
