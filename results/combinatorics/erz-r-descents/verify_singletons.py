from itertools import combinations, permutations

N = 8
T = 10**20  # Encoding of t; all signed coefficients are smaller than T/2.
O = [1] + [0]*N


def add(a,b):
    return [x+y for x,y in zip(a,b)]


def scale(a,c):
    return [c*x for x in a]


def mul(a,b):
    return [sum(a[i]*b[n-i] for i in range(n+1)) for n in range(N+1)]


def shift(a):
    return [0]+a[:-1]


def main():
    H = [[[[0]*(N+1) for _ in range(N+1)] for r in range(N+1)] for f in range(2)]
    powers = [T**k for k in range(N+1)]
    for n in range(1,N+1):
        for p in permutations(range(1,n+1)):
            forbidden = [False,False]
            for a,b,c in combinations(p,3):
                if a<c<b:
                    forbidden[0]=True
                if c<a<b:
                    forbidden[1]=True
                if all(forbidden):
                    break
            drops = [a-b for a,b in zip(p,p[1:])]
            for f in range(2):
                if not forbidden[f]:
                    for r in range(N+1):
                        H[f][r][n-p[0]][n] += powers[sum(d>r for d in drops)]

    C = [1]
    for n in range(1,N+1):
        C.append(sum(C[j]*C[n-1-j] for j in range(n)))
    P = [O]
    for _ in range(N):
        P.append(mul(P[-1],shift(C)))

    checks=0
    for r in range(N+1):
        for f in range(2):
            h=H[f][r]
            F=O[:]
            for row in h:
                F=add(F,row)
            U=add(F,scale(O,-1))
            G=add(O,scale(U,T))
            if f == 1:
                K=[c if d<r else 0 for d,c in enumerate(C)]
                assert mul(U,add(O,scale(shift(K),T-1))) == shift(mul(F,G)), (f,r)
                checks+=1
                continue
            for d in range(-1,r):
                left=F if d<0 else O if d==0 else h[d-1]
                rhs=shift(mul(left,G))
                for a in range(r):
                    v=[0]*(N+1)
                    v[a]=C[a] if d<0 else P[d][a]
                    for j in range(r-a):
                        rhs=add(rhs,scale(shift(mul(v,h[j])),1-T))
                assert (U if d<0 else h[d]) == rhs, (f,r,d)
                checks+=1
    print(f'{checks} equation checks through length {N} passed.')


if __name__ == '__main__':
    main()
