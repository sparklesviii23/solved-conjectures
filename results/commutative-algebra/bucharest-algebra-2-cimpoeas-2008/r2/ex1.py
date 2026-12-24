import sys; sys.path.insert(0,'.')
from rigid import cycfam, match, pc
w=4; r=9
S=cycfam(r,w); small=[A for A in S if pc(A)<=w]
cl={A:match(A,r) for A in small}; full=(1<<r)-1
cover={}
for A in small:
    free=(full&~cl[A])&~A; s=free
    while True:
        cover.setdefault(A|s,[]).append(A)
        if s==0: break
        s=(s-1)&free
rigid=set(A for A in small if cover[A]==[A])
st=lambda m:''.join('1' if m>>i&1 else '.' for i in range(r))
n=0
for Y,As in cover.items():
    R=[A for A in As if A in rigid]
    if len(R)>1 and pc(Y)<=w and n<6:
        n+=1
        print('Y',st(Y),'A:',[st(A) for A in R],'cl:',[st(cl[A]) for A in R])
