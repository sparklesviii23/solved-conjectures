# Search (w, delta), n>=3, delta != 0 with prod(w_i+delta) == prod(w_i)
# and a quasi-homogeneous V nonvanishing on every coordinate axis
# (for each j some i with delta+w_i >= 0 and w_j | delta+w_i).
import itertools, math
hits=[]
for n in (3,4,5):
  for w in itertools.combinations_with_replacement(range(1,13),n):
    P=math.prod(w)
    for d in range(-30,0):
      if math.prod(x+d for x in w)!=P: continue
      ok=all(any(d+wi>=0 and (d+wi)%wj==0 for wi in w) for wj in w)
      if ok: hits.append((w,d))
print(len(hits), hits[:20])
