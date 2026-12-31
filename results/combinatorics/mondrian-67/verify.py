"""Recompute the area windows, verify Gaillard's dissection and audit the replay."""
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys

N, WIDTH = 67, 15
AREA = N*N
BASE = Path(__file__).resolve().parent


def check_upper():
    lean = (BASE/'Proof.lean').read_text().split('def witness : List Tile := [',1)[1].split(']',1)[0]
    coordinates = re.findall(r'⟨(\d+), (\d+), (\d+), (\d+)⟩', lean)
    assert (BASE/'witness.txt').read_text().splitlines() == [
        f'{x}x{y};{w}x{h}' for x,y,w,h in coordinates]
    cover = set()
    seen = set()
    for line in (BASE/'witness.txt').read_text().splitlines():
        # Transposing the two Cartesian axes leaves the defect unchanged.
        x, y, w, h = map(int, re.fullmatch(r'(\d+)x(\d+);(\d+)x(\d+)', line).groups())
        assert w*h > 0 and x+w <= N and y+h <= N
        shape = tuple(sorted((w, h)))
        assert shape not in seen
        seen.add(shape)
        for i in range(x, x+w):
            for j in range(y, y+h):
                assert (i, j) not in cover
                cover.add((i, j))
    areas = [a*b for a, b in seen]
    assert len(cover) == AREA and len(areas) == 20
    assert (min(areas), max(areas)) == (216, 232)
    print(f'Upper bound: {len(cover)} cells, {len(seen)} shapes, areas {min(areas)}..{max(areas)}, defect 16.')


def subsets(low, shapes):
    # The flag records whether a tile actually attains the putative minimum.
    cnt = {(0, 0, False): 1}
    for x, y in shapes:
        a = x*y
        for (total, k, hit), mult in list(cnt.items()):
            if total+a <= AREA:
                state = (total+a, k+1, hit or a == low)
                cnt[state] = cnt.get(state, 0) + mult
    return Counter({(k, low): n for (total, k, hit), n in cnt.items()
                    if total == AREA and hit and k >= 2})


def audit():
    candidates = defaultdict(list)
    for x in range(1, N+1):
        for y in range(x, N+1):
            candidates[x*y].append((x, y))
    all_sets, filtered = Counter(), Counter()
    for low in sorted(candidates):
        if 2*low > AREA:
            break
        shapes = [tile for a in range(low, low+WIDTH+1)
                  for tile in candidates.get(a, ())]
        if sum(x*y for x, y in shapes) < AREA:
            continue
        all_sets.update(subsets(low, shapes))
        b = min(x for x, y in shapes)
        filtered.update(subsets(low, [(x, y) for x, y in shapes
                                      if y == N or N-y >= b]))
    assert sum(all_sets.values()) == 93349
    assert len({low for k, low in all_sets}) == 64
    assert min(all_sets)[0] == 4 and max(all_sets)[0] == 26
    print('Exact area sums:', sum(all_sets.values()), 'sets in 64 minimum-area windows, 4 to 26 tiles.')
    print('After excluding unfillable strips:', sum(filtered.values()), 'sets in', len(filtered), 'windows.')
    assert all(2 <= k <= 26 and 1 <= low <= 2250 for k, low in filtered)
    assert len(filtered) == 52 and sum(filtered.values()) == 19079
    assert (25 not in {k for k, _ in filtered})
    return filtered


def replay_counts(path, predicted):
    seen = {}
    calls = 0
    for line in path.read_text().splitlines():
        k, low, count, lo, hi, total, *by_depth = map(int, line.split())
        assert 1 <= lo <= hi <= N
        assert (k, low) in predicted and predicted[k, low] == count
        a = seen.setdefault((k, low), set())
        domain = set(range(lo, hi+1))
        assert not a & domain
        a.update(domain)
        assert len(by_depth) == k+1 and by_depth[0] == 1
        assert min(by_depth) == 0 and by_depth[-1] == 0
        assert sum(by_depth) == total
        calls += total
    assert set(seen) == set(predicted)
    assert all(len(sides) == N for sides in seen.values())
    assert calls == 65911346546
    print('Recorded search:', calls, 'calls across', len(seen), 'windows. No complete packing.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled.')
    check_upper()
    expected = audit()
    if len(sys.argv) > 1:
        replay_counts(Path(sys.argv[1]), expected)
