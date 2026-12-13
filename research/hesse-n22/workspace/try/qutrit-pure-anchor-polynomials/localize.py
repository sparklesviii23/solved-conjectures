from grid import *
def kernel(s,x):
    h,e=trig(x[2],2)
    a,b=trig(x[3],3)
    return s*h*a+h*h*(a*a-b*b)
def adjust(sign,x,c=.1,sc=False):
    data=inputs(sign,x)
    data[0][0,0]-=c*(2 if sc else kernel(sign,x))
    return data
def lim(sign,x,c=.1,sc=False):
    data=adjust(sign,x,c,sc)
    A,z,R,h=dual(data,500,.00002)
    return A,float(np.linalg.inv(R)[0,0])if A>0 else None
def scan(task):
    s,x,k=task
    A,_=lim(s,x,k)
    return A,x,kernel(s,x)
if __name__=="__main__":
    for x in [(.4492,.4492,.375,.78125),(.453125,.453125,.3125,.78125),(.45,.45,.34,.78),(.46,.46,.305,.77),(.47,.47,0.,0.),(.375,.375,.25,0),(.375,.375,0,0),(.48,.48,.5,.25)]:
        s=-1 if x[-1]>.6 else 1
        print(s,x,round(kernel(s,x),6),*[round(lim(s,x,c)[0],6)for c in [0,.03,.06,.09,.15,.25]])
