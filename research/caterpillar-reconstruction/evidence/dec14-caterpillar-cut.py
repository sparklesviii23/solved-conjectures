# Arithmetic check of carries for cut.md (all assertions required).
def run(u, n, a, b, lim=10):
    d=[]
    cost=c2=c3=0
    for j in range(n):
        t=int(j<a)-int(b<=j<a+b)
        last=d[-1] if j else 0
        z=t-last+(d[j-u] if j>=u else 0)
        v=(z+3*c2-2*c3+3)%6-3
        assert (c2+z-v)%2==(c3+z-v)%3==0
        c2,c3=-(c2+z-v)//2,-(c3+z-v)//3
        if abs(v)>2:return None
        cost+=abs(v-last)
        if cost>lim:return None
        d.append(v)
    return d,cost,c2,c3

def small():
    count=0
    for u in range(2,32):
        n=6*u+1
        for a in range(1,n+1):
            for b in range(a,n+1):
                count+=1
                assert run(u,n,a,b) is None,(u,a,b)
    return count

def big():
    # u>=32; normalize the three windows to origin, 32 and 64.
    low=high=0
    for c in range(2,11,2):
        for d in range(1,12):
            for j in range(3):
                sol=run(32,32*j+24,c,d)
                if sol is None:break
                D,cost,c2,c3=sol
                assert D[-1]==c2==c3==0, (c,d,D,c2,c3)
            assert sol is None,(c,d,sol)
            low+=1
        # d>=12, in shifted coordinates test u+[0,11].
        for v in range(-11,13):
            def B(i):return int(0<=i<c and i%2==0)
            last=-B(-1-v)
            cost=c2=c3=0
            for j in range(12):
                z=-int(v<=j<v+c)-last+B(j)
                w=(z+3*c2-2*c3+3)%6-3
                assert (c2+z-w)%2==(c3+z-w)%3==0
                c2,c3=-(c2+z-w)//2,-(c3+z-w)//3
                cost+=abs(w-last)
                if abs(w)>2 or cost>10:break
                last=w
            else:assert False,(c,v,cost,c2,c3)
            high+=1
    return low,high
if __name__=='__main__':
    print(small(),big())
