from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import verify_extra
from audit3 import *
if __name__=='__main__':
    data=load(sys.argv[1])
    check_frame(data,frame);check_frame(data,padded)
    for key,pos in [('gram',0),('gram',-1),('z',0),('z',-1)]:mutate(data,key,pos)
