from harmonic import *
import recover
vis=Q(env("VIS",".79313"))
recover.record(sdp.wt)
info=sdp.wt.info(blocks4(int(sys.argv[1]),(1-vis)/3))
solver.solve([info],int(env('IT',48)),float(env('TOL',2.e-8)))
