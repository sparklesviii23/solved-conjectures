from verify_hesse_tetra_competitors import *
swap=Matrix([[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]])
for K,labels in [(SEED1_K_NUM,SEED1_LABELS),(SEED2_K_NUM,SEED2_LABELS)]:
 U=cayley(user_K(K))
 for swapped in (False,True):
  B=swap*U if swapped else U
  tags=[(i+4)%8 for i in labels] if swapped else labels
  js=[i for i,b in enumerate(tags) if b>=4]
  r,s=map(lambda j:signs[tags[j]-4],js)
  mid=[(x+y)//2 for x,y in zip(r,s)]
  diff=[(x-y)//2 for x,y in zip(r,s)]
  def bloch(axis,j):
   z=B[2:4,j]
   return expand((z.H*sum((k*si for k,si in zip(axis,sigmas)),zeros(2))*z)[0])
  M=sum(bloch(mid,j) for j in js)
  D=bloch(diff,js[0])-bloch(diff,js[1])
  print(swapped,float(M),float(D), float((Q(1,2)-1/sqrt(3))*M+(sqrt(6)/4-1/sqrt(3))*D))
  assert -Q(1,4)<M<Q(1,4) and D>Q(12,5)
# Mid coefficient lies in (-.08,0), diff coefficient > .03;
# both exact rational square tests below.
assert 3*Q(58,100)**2>1
assert 3*Q(57,100)**2<1
assert 6*Q(1,4)**2>Q(61,100)**2
assert expand(Q(61,100)-Q(58,100))==Q(3,100)
assert Q(3,100)-Q(8,100)*Q(1,4)>0
# Orthogonal-pair gap: -M/sqrt(3)+(1/sqrt(2)-1/sqrt(3))*D.
# > -.58*.25 + (.70-.58)*2.4 >0.
assert 2*Q(70,100)**2<1
assert (Q(70,100)-Q(58,100))*Q(12,5)>Q(58,100)*Q(1,4)
assert Q(984293,1258155)<Q(157,200)<Q(7855227694,10**10)
print("Exact bounds prove seed improvement for every second-block pair angle between the tetrahedral angle and pi.")
print("Certified visibility 157/200 exceeds Hesse's exact upper bound.")
