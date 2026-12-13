from scan import *
from fractions import Fraction as Q
def additional():
    seq=coarse+list(range(6250,7601,100))+list(range(6900,7225,25))
    seq+=list(range(12000,17001,300))+list(range(13300,15151,100))+list(range(14000,14301,50))
    seq+=list(range(4700,6201,300))+[500,9500,18000,22000,28000,33000,50000]
    return sorted(set(seq))
if __name__=="__main__":scan(additional(),float(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
