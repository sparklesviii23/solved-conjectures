def back(H,D=2,debug=False):
 S={0}
 for t in range(H):
  k=H-t
  S={(r+d*k)//2 for r in S for d in range(D+1) if not (r+d*k)%2}
  a=-1; prev=-2; z=0; L=0
  for x in sorted(S):
   if x!=prev+1:l=x
   if x-l+1>L:z=l;L=x-l+1
   prev=x
  if debug:print(k-1,t+1,len(S),L,z, max(S),sorted(set(range(k+1))-S)[:20])
  if L>=k or len(S)==D*(k+1):return (t+1,len(S),L,z)
if __name__=='__main__':
 for m in range(3,19):
  print(m,back(1<<m))
 back(1024,2,True)
