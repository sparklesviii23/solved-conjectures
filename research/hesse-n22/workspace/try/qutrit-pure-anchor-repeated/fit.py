import nets,sys
sys.path.insert(0,str(nets.base/'qutrit-pure-anchor-rational'))
from discover import solve
if __name__=="__main__":solve(sys.argv[1],sys.argv[2],int(sys.argv[3]))
