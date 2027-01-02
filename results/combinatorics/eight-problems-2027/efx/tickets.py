"""Exact algorithm for personalized bivalued goods with binary multiplicities.

solve(rows, stock) accepts positive integer or Fraction entries and positive
integer stocks. The return value is (allocation by counts, column prices,
level, number of freezes). All flow and ordering operations use exact data.
"""
from collections import deque
from fractions import Fraction as Q
from math import ceil, lcm
from random import Random


def flow(agents, goods, caps, stocks, likes, inf):
    """Integral maximum flow. Agent -1 denotes the dummy class."""
    adj = {}
    def edge(a,b,k):
        adj.setdefault(a,{})[b] = k
        adj.setdefault(b,{})[a] = 0

    for j in goods:
        edge(-j-2,-1,stocks[j])  # column -2-j
    for i in agents:
        edge(0,i+2,caps[i])
        for j in goods:
            if i==-1 or j in likes[i]:
                edge(i+2,-2-j,inf)
    total = 0
    while True:
        parent = {0:None}
        todo = deque([0])
        while todo and -1 not in parent:
            a = todo.popleft()
            for b,k in adj.get(a,{}).items():
                if k and b not in parent:
                    parent[b] = a
                    todo.append(b)
        if -1 not in parent:
            break
        k = inf
        b = -1
        while b:
            k = min(k,adj[parent[b]][b])
            b = parent[b]
        total += k
        b = -1
        while b:
            a = parent[b]
            adj[a][b] -= k
            adj[b][a] += k
            b = a
    return total,adj


class Market:
    def __init__(self, agents, goods, lower, upper):
        self.agents = agents
        self.goods = goods
        self.lower = lower
        self.upper = upper


def solve(rows, stock):
    n,k = len(rows),len(stock)
    m = sum(stock)
    assert m and n and min(stock)>0 and all(len(row)==k for row in rows)
    b = []
    likes = []
    for row in rows:
        assert min(row)>0 and len(set(row))<=2
        likes.append({j for j,v in enumerate(row) if v>min(row)})
        b.append(Q(max(row))/min(row) if max(row)>min(row) else Q(2))
    den = lcm(*(v.denominator for v in b))
    prices = [None]*k
    out = [[0]*k for _ in rows]
    frozen = {}
    live = [Market(list(range(n)), list(range(k)), Q(1),None)]
    start,stop = 0,int(den*m*(1+max(b)))
    steps = 0
    advanced = set()

    def greedy(M,t,ties):
        # Keys are compared only within a bid block after comparing bids.
        def key(i,h):
            if i==-1:
                return (-Q(1),1,h,i)
            if h==1 or (h-1)*b[i]<t:
                return (-b[i],1,h,i)
            if (h-1)*b[i]==t:
                return (-b[i],3,h,i)
            v = t/(h-1)
            return (-v,0 if (v,i) in ties else 2,-b[i],i,h)

        result = {}
        for i in M.agents:
            lo,hi = 0,m+1
            while hi-lo>1:
                h = (lo+hi)//2
                cut = key(i,h)
                if cut[0]>-1 or (cut[0]==-1 and cut[1]>1):
                    hi = h
                    continue
                caps = {i:h-1}
                for a in M.agents:
                    if a==i:
                        continue
                    v = -cut[0]
                    if b[a]<v:
                        caps[a] = 0
                        continue
                    # At v the last possible ticket is 1+floor(t/v).
                    last = min(m+1, 1+int(t//v))
                    if key(a,last)<cut:
                        caps[a] = last
                    elif b[a]>v:
                        caps[a] = last-1
                    else:
                        l,r = 0,last
                        while r-l>1:
                            d = (l+r)//2
                            if key(a,d)<cut:
                                l = d
                            else:
                                r = d
                        caps[a] = l
                old = flow(M.agents,M.goods,caps,stock,likes,m)[0]
                caps[i] += 1
                new = flow(M.agents,M.goods,caps,stock,likes,m)[0]
                if old<new:
                    lo = h
                else:
                    hi = h
            result[i] = lo
        return result

    def match(M,t,h):
        caps = {i:h[i] for i in M.agents}
        size = sum(stock[j] for j in M.goods)
        caps[-1] = size-sum(caps.values())
        assert caps[-1]>=0
        total,adj = flow(M.agents+[-1],M.goods,caps,stock,likes,m)
        assert total == size
        for j in M.goods:
            prices[j] = M.lower
            for i in M.agents:
                out[i][j] = adj[-j-2].get(i+2,0)
        # Tickets with a common owner have identical outgoing edges.
        for a in M.agents:
            bid = min(b[a],t/h[a]) if h[a] else b[a]
            if bid<=M.lower:
                continue
            seen = set()
            todo = [a]
            while todo:
                i = todo.pop()
                for j in M.goods:
                    if j not in seen and j in likes[i]:
                        seen.add(j)
                        prices[j] = max(prices[j],bid)
                        todo.extend(u for u in M.agents if out[u][j])
        for j in M.goods:
            assert M.upper is None or prices[j]<=M.upper
            assert not adj[-j-2].get(1,0) or prices[j]==1
        return {i:min((prices[j] for j in M.goods if j in likes[i]),default=None)
                for i in M.agents}

    def state(t,ties):
        h = [0]*n
        x = [0]*n
        for M in live:
            for i,d in greedy(M,t,ties).items():
                h[i] = d
        slack = []
        for i in range(n):
            if i in frozen:
                h[i],p = frozen[i]
            else:
                p = b[i]
            a = t-h[i]*p
            x[i] = max(0,ceil(a))
            if x[i]==a:
                slack.append(i)
        return sum(h)+sum(x),h,x,slack

    def finish(t,S):
        F,h,x,slack = S
        assert F<=m<=F+len(slack)
        for i in slack[:m-F]:
            x[i] += 1
        for M in live:
            match(M,t,h)
        need = list(x)
        for j in range(k):
            rest = stock[j]-sum(row[j] for row in out)
            assert rest>=0 and (not rest or prices[j]==1)
            for i in range(n):
                more = min(rest,need[i])
                out[i][j] += more
                need[i] -= more
                rest -= more
            assert not rest
        assert not any(need)
        verify(rows,stock,out,prices,t)
        return out,prices,t,steps

    while True:
        lo,hi = start,stop
        while lo<hi:
            mid = (lo+hi)//2
            if state(Q(2*mid+1,2*den),set())[0]>=m:
                hi = mid
            else:
                lo = mid+1
        if lo!=start:
            advanced = set()
        t = Q(lo,den)
        S = state(t,advanced)
        assert S[0]<=m
        if S[0]==m:
            return finish(t,S)
        # All overtakes, moving one continuing ticket at a time.
        moves = []
        if lo<stop:
            for p in set(b+[Q(1)]):
                q = t/p
                if q.denominator!=1 or not 1<=q<=m:
                    continue
                moves.extend((p,i) for i in range(n) if b[i]>p and (p,i) not in advanced)
        for p,i in sorted(moves,key=lambda z:(-z[0],-b[z[1]],z[1])):
            advanced.add((p,i))
            T = state(t,advanced)
            assert S[0]<=T[0]<=S[0]+ceil(p)
            if T[0]==m:
                return finish(t,T)
            if T[0]<m:
                S = T
                continue
            advanced.remove((p,i))
            R = m-S[0]
            assert 0<R<p
            M = next(M for M in live if i in M.agents)
            pi = match(M,t,S[1])
            assert pi[i]==p and S[1][i]*p==t
            for a in M.agents:
                if pi[a]==p:
                    frozen[a] = (S[1][a],p)
            live.remove(M)
            for lower in (True,False):
                agents = [a for a in M.agents if pi[a]!=p and
                          ((pi[a] is not None and pi[a]<p)==lower)]
                goods = [j for j in M.goods if prices[j]!=p and ((prices[j]<p)==lower)]
                live.append(Market(agents,goods,M.lower if lower else p,
                                   p if lower else M.upper))
            steps += 1
            assert steps<=n
            start = lo
            assert lo+R*den<=stop
            stop = lo+R*den
            assert state(t,advanced)[:3]==S[:3]
            break
        else:
            assert lo<stop
            return finish(t,S)


def verify(rows,stock,out,prices,t):
    """Check all price conditions and also all EFX inequalities directly."""
    assert list(map(sum,zip(*out)))==list(stock)
    assert min(prices)>=1
    for i,X in enumerate(out):
        v = rows[i]
        assert min(X)>=0
        fav = [j for j in range(len(v)) if v[j]>min(v)]
        p = min([prices[j] for j in fav],default=None)
        b = Q(max(v))/min(v)
        h = sum(X[j] for j in fav)
        for j,c in enumerate(X):
            if c:
                if j in fav:
                    assert prices[j]==p and p<=b
                else:
                    assert prices[j]==1
        if p is not None and b>p:
            assert h>=t//p and sum(X)-h<p
        P = sum(c*z for c,z in zip(X,prices))
        assert P>=t
        assert all(P-z<=t for c,z in zip(X,prices) if c)
        own = sum(c*z for c,z in zip(X,v))
        for Y in out:
            other = sum(c*z for c,z in zip(Y,v))
            assert all(other-z<=own for c,z in zip(Y,v) if c)


def main():
    gen = Random(5013718)
    counts = {}
    for trial in range(500):
        n = gen.randrange(2,7)
        k = gen.randrange(2,6)
        b = [gen.choice([Q(5,2),Q(7,3),Q(3),Q(5),Q(7),Q(23,2)]) for _ in range(n)]
        rows = [[gen.choice([1,1,v]) for _ in range(k)] for v in b]
        stock = [gen.randrange(1,8) for _ in range(k)]
        try:
            a = solve(rows,stock)
        except Exception:
            print(rows,stock)
            raise
        counts[a[3]] = counts.get(a[3],0)+1
    print('Personalized bivalued tests by freeze count',sorted(counts.items()))
    r = solve([[8,1,1],[5,1,1],[1,8,1],[1,Q(5,2),1]],[2,3,4])
    assert r[3]==2
    print('Nested overshoot example',r[0])
    rows = [[2,1,1,1],[3,3,1,1],[1,4,4,1]]
    stock = [10**24+1,10**24+37,10**24+19,5*10**24+17]
    a = solve(rows,stock)
    print('Binary stock total',sum(stock),'certified at level',a[2])


if __name__=='__main__':
    main()
