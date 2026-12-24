import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from groups import load_library
t=time.time()
lib = load_library(32)
for n in sorted(lib): print(n, len(lib[n]))
print("total", sum(len(v) for v in lib.values()), "time", round(time.time()-t,1))
