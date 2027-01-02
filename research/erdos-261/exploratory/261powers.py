def back(H,maxspan=None):
 S={0}
 alive=[]
 times=[]
 for t in range(1,min(maxspan or H-2,H-2)+1):
  k=H-t+1
  S={(r+k*d)//2 for r in S for d in range(1 if t==1 else 0,2) if (r+k*d)%2==0}
  if not S:break
  if k-1 in S:alive.append(t)
  if (not t&(t-1)):times.append((t,len(S)))
 return t,alive,times
if __name__=='__main__':
 for m in range(3,62):
  H=1<<m
  print(m,*[back(H-i,500000)[:2] for i in [0,2]])
