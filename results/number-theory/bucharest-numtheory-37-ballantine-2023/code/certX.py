import sys
exec(open(__import__('os').path.join(__import__('os').path.dirname(__file__),'cert.py')).read().split("if __name__")[0])
K0=int(sys.argv[1])
def onem(e): f=[0]*(e+1); f[0]=1; f[e]=-1; return f
N=[0]
for k in range(0,K0+1):
    t=[0]*(k*k+8*k+1); t[-1]=1
    for i in range(k+1,K0+1): t=polymul(t,onem(2*i))
    if len(t)>len(N): N=N+[0]*(len(t)-len(N))
    for i,x in enumerate(t): N[i]+=x
N=polymul(N,[1,1]); N=polymul(N,onem(10)); N=polymul(N,onem(14))
ok,w=check(N,[2*i for i in range(1,K0+1)])
print('K0',K0,'certificate',ok,w)
