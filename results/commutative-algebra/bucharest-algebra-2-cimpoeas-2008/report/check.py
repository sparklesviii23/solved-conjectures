"""Independent finite sanity check of the marking construction in section 1."""
count=pairs=0
for m in range(2,17):
    for w in range(1,16//m+1):
        r=m*w+1
        pairs+=1
        allbits=(1<<r)-1
        groups={}
        for s in range(1,1<<r):
            count+=1
            hit=all(s & sum(1<<((i+j)%r) for j in range(w)) for i in range(r))
            perm=sum(1<<((i*m)%r) for i in range(r) if s>>i&1)
            pts=[i for i in range(r) if perm>>i&1]
            marks=sum(1<<x for x,y in zip(pts,[pts[-1]-r]+pts[:-1]) if (x-y)%m)
            assert marks
            if marks not in groups:
                t=[i for i in range(r) if marks>>i&1]
                upper=sum(1<<(j%r) for x,y in zip(t,t[1:]+[t[0]+r]) for j in range(x,y,m))
                assert upper.bit_count()>=w+1
                groups[marks]=[upper,hit,0]
            hi,expected,_=groups[marks]
            assert hit==expected and (perm|hi)==hi
            groups[marks][2]+=1
        for lo,(hi,hit,num) in groups.items():
            assert num==1<<(hi^lo).bit_count()
print("passed",pairs,"parameter pairs and",count,"subsets")
