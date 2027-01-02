def coins(b,dmax,lo=1):
 states={(0,0):[]}
 for i in range(lo,b+1):
  states={(x+(d<<(b-i)),y+i*(d<<(b-i))):ds+[d] for (x,y),ds in states.items() for d in range(dmax+1) if x+(d<<(b-i))<=1<<b}
 return states
for D in (2,3):
 for b in range(2,10):
  # positions 2..b to leave space for last carry
  M=1<<b
  cand=coins(b,D,2)
  pairs=[(p,x) for p,x in cand if 3*p<=M and 4*p>=M]
  uniq={h:next(((p,x) for p,x in pairs if (h*p+x)%M==0),None) for h in range(M)}
  print(D,b,len(cand),len(pairs),[h for h in uniq if not uniq[h]][:40], sum(1 for h in uniq if not uniq[h]))
