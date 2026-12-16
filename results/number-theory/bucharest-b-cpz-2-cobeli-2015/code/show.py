import sys
p=int(sys.argv[1]); N=int(sys.argv[2])
def v(n):
    c=0
    while n%p==0: n//=p; c+=1
    return c
a=[v(n) for n in range(1,N+1)]
j=0
while a:
    print(' '*j+''.join('.' if x==0 else str(x) for x in a)); a=[abs(a[i]-a[i+1]) for i in range(len(a)-1)]; j+=1
    if j>int(sys.argv[3]): break
