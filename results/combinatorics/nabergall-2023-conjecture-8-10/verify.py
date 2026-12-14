"""Direct and stack counts of bipartite one-terminal diagrams."""
from functools import lru_cache
from math import comb

def pairings(vertices):
    if not vertices:
        yield ()
        return
    for i,b in enumerate(vertices[1:],1):
        for rest in pairings(vertices[1:i]+vertices[i+1:]):
            yield ((vertices[0],b),)+rest

def valid(chords):
    colors = {}
    sinks = 0
    for i in reversed(range(len(chords))):
        a,b = chords[i]
        later = {colors[j] for j,(c,d) in enumerate(chords) if a<c<b<d}
        if len(later)>1:
            return False
        if not later:
            sinks += 1
            if sinks>1:
                return False
            colors[i] = 0
        else:
            colors[i] = 1-later.pop()
    return sinks == 1

@lru_cache(None)
def colored(left,word):
    # word records active colors from earliest to latest opening.
    if left == 0 and len(word) == 1:
        return 1
    total = 0
    if left:
        total = colored(left-1,word+"a")+colored(left-1,word+"b")
    if word:
        # Only the last opening of the other color may close
        # without creating a terminal chord before the end.
        j = word.rfind("a" if word[-1]=="b" else "b")
        if j>=0:
            total += colored(left,word[:j]+word[j+1:])
    return total

def baxter(m):
    num = sum(comb(m,j-1)*comb(m,j)*comb(m,j+1) for j in range(1,m))
    den = m*comb(m,2)
    assert num%den == 0
    return num//den

for m in range(2,8):
    assert sum(map(valid,pairings(tuple(range(2*m))))) == baxter(m)
print("Direct uncolored enumeration, m=2..7:",[baxter(m) for m in range(2,8)])
for m in range(2,16):
    assert colored(m,"") == 2*baxter(m)
print("Two-color recurrence divided by two, m=2..15:",[baxter(m) for m in range(2,16)])
