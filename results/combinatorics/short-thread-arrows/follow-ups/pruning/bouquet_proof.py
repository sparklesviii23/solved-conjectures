"""Exact six-edge universal (1,2,3) freeing response certificate."""
from functools import lru_cache

def opts(s):
    # Edges 0; 1,2; 3,4,5 are successive edges of legs. Positive = away from hub.
    for i,x in enumerate(s):
        if x:continue
        for sign in (-1,1):
            t=s[:i]+(sign,)+s[i+1:]
            if any(t[a]*t[b]==-1 for a,b in [(1,2),(3,4),(4,5)]):continue
            yield sign*(i+1),t

def safe(s):
    v={s[i] for i in (0,1,3)}
    return 0 in v or v=={-1,1}

@lru_cache(None)
def P(s):
    return safe(s) and all(any(P(u) for j,u in opts(t)) for i,t in opts(s))

def encode(s): return ''.join('0+-'[x] for x in s)
def replay():
    s=(0,)*6
    assert P(s)
    reached={s};todo=[s];rows=[];h={}
    while todo:
        s=todo.pop(); assert safe(s)
        replies=[]
        for i,t in opts(s):
            j,u=next((j,u) for j,u in opts(t) if P(u))
            assert safe(u)
            replies.append(f'{i}:{j}')
            if u not in reached:reached.add(u);todo.append(u)
        rows.append((encode(s),' '.join(replies)))
        n=sum(x!=0 for x in s);h[n]=h.get(n,0)+1
    print('protected states:',len(rows),'by number of interior marks:',dict(sorted(h.items())))
    print('challenge/reply pairs:',sum(len(v.split()) for k,v in rows))
    for k,v in sorted(rows):print(k,v)
    return rows
if __name__=='__main__':replay()
