import sys
sys.path.insert(0,'.')
from gen import out
def Gp(p):
    W=lambda i:i; X=lambda i:p+i; Y=lambda i:2*p+i; Z=lambda i:3*p+i; E=[]
    for i in range(p-1): E+=[(Y(i),Y(i+1)),(Z(i),Z(i+1)),(W(i),Y(i+1)),(W(i),Z(i+1))]
    for i in range(p): E+=[(X(i),Y(i)),(Y(i),W(i)),(W(i),Z(i)),(Z(i),X(i))]
    for i in range(1,p): E+=[(X(i),Y(i-1)),(X(i),Z(i-1))]
    return 4*p,E
if __name__=="__main__":
    for p in range(1,31): out(f"G{p}",*Gp(p))
