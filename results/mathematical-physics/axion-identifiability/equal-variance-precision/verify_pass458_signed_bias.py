from fractions import Fraction as F
times=0
for M in range(2,31):
    for off in (F(0),F(1,128),F(1,64),F(1,32)):
        intensity=[F(1,16)]+[off/(M-1)]*(M-1)
        for wc in (1,2,4,8):
            w=[F(wc)]+[F(1-wc,M-1)]*(M-1)
            assert sum(w)==1 and max(map(abs,w))==abs(w[0])
            assert abs(sum(a*b for a,b in zip(w,intensity)))>=abs(w[0])/32
            times+=1
print(f'{times} rational signed diagonal-dominance checks')
