"""Verify a normal magic square and its retention by two algorithms."""
from pathlib import Path
import heapq
import sys
import re

def require(test, message):
    if not test:
        raise ValueError(message)

def verify(matrix):
    n = 10
    require(len(matrix) == n and all(len(row) == n for row in matrix), 'Bad size')
    flat = [v for row in matrix for v in row]
    require(sorted(flat) == list(range(1, n*n+1)), 'Wrong labels')
    diagonal = [sum(matrix[i][j(i)] for i in range(n)) for j in (lambda i: i, lambda i: n-1-i)]
    for name, totals in [('rows', list(map(sum, matrix))), ('columns', list(map(sum, zip(*matrix)))), ('diagonals', diagonal)]:
        require(all(x == 505 for x in totals), f'Wrong sum for {name}')
        print(name, *totals)
    edge = {i for i in range(100) if i // n in (0, n-1) or i % n in (0, n-1)}
    def neighbors(i):
        x, y = divmod(i, n)
        for a,b in [(x+1,y), (x-1,y), (x,y+1), (x,y-1)]:
            if 0 <= a < n and 0 <= b < n:
                yield a*n + b
    level = [101]*100
    queue = []
    for i in edge:
        level[i] = flat[i]
        heapq.heappush(queue, (level[i],i))
    while queue:
        l, i = heapq.heappop(queue)
        if l != level[i]:
            continue
        for j in neighbors(i):
            v = max(l, flat[j])
            if v < level[j]:
                level[j] = v
                heapq.heappush(queue, (v,j))
    # Independent level-set calculation by simultaneous relaxation.
    volume = [0]*100
    for z in range(1,101):
        low = {i for i,x in enumerate(flat) if x < z}
        reached = {i for i in low if i < 10 or i >= 90 or i%10 in (0,9)}
        while True:
            new = {i for i in low if any(abs(j//10-i//10)+abs(j%10-i%10)==1 for j in reached)}
            if new <= reached:
                break
            reached |= new
        for i in low-reached:
            volume[i] += 1
    require(volume == [l-h for l,h in zip(level,flat)], 'Per-cell disagreement')
    # Verify a static certificate for every path minimum.
    require(all(level[i] == flat[i] for i in edge), 'Wet boundary')
    require(all(level[i] >= flat[i] for i in range(100)), 'Negative depth')
    for i in range(100):
        if level[i] > flat[i]:
            require(all(level[j] >= level[i] for j in neighbors(i)), 'Low neighbor')
    drains = set(edge)
    for _ in range(100):
        before = len(drains)
        drains.update({i for i in range(100) if any(
            level[j] <= level[i] and j in drains for j in neighbors(i))})
        if len(drains) == before:
            break
    require(len(drains) == 100, 'Missing nonincreasing escape paths')
    print('certified levels')
    for i in range(0,100,10):
        print(' '.join(f'{x:3d}' for x in level[i:i+10]))
    print('depths')
    for i in range(0,100,10):
        print(' '.join(f'{x:2d}' for x in volume[i:i+10]))
    print('spill heights and contributions')
    for z in sorted(set(l for l,x in zip(level,flat) if l > x)):
        cells = [x for x,l in zip(flat,level) if x < l == z]
        print(f'{z}: {len(cells)} * {z} - {sum(cells)} = {len(cells)*z-sum(cells)}')
    print('retention',sum(volume))
    require(sum(volume) == 2272 and sum(volume) > 2267, 'Unexpected total')
    base = Path(__file__).resolve().parent
    lean = (base/'Proof.lean').read_text()
    paper = (base/'paper.tex').read_text()
    arrays = re.findall(r'\\begin\{array\}\{r{10}\}(.*?)\\end\{array\}', paper, re.S)
    require(len(arrays) == 2, 'Paper tables')
    for tag, values, block in zip(('grid', 'spill'), (flat, level), arrays):
        literal = lean.split('def ' + tag + ' : Array Nat := #[')[1].split(']')[0]
        for table in (literal, block):
            require(list(map(int, re.findall(r'\d+', table))) == values, tag + ' differs')
    print('The paper and Lean arrays agree with the grid and computed spill heights.')
    return sum(volume)

if __name__ == '__main__':
    data = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('artmeier.txt')
    verify([list(map(int, row.split())) for row in data.read_text().splitlines()])
