import sys; sys.argv=['x','40']
from hunt import *
for j in (0,6,8,7): print(run_safe(j)["job"], {k:v for k,v in run_safe(j).items() if k in("start","v","error")})
