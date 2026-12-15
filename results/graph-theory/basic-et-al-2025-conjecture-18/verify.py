"""Replay the finite reduction, then compute the sharpness example separately."""

import os
import subprocess
import tempfile
from itertools import combinations_with_replacement
from pathlib import Path


def families():
    expected = """family 0: 143569 graphs (with repetitions), 139661 one-move, 3900 in 2 moves, 8 in 3 moves
family 1: 7560 graphs (with repetitions), 7144 one-move, 416 in 2 moves
family 2: 35146 graphs (with repetitions), 34482 one-move, 664 in 2 moves
family 3: 10596 graphs (with repetitions), 7624 one-move, 2956 in 2 moves, 16 in 3 moves
All generated cases passed."""
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "finite"
        subprocess.run(
            [
                os.environ.get("CXX", "c++"),
                "-O2",
                "-std=c++17",
                "finite.cpp",
                "-o",
                str(path),
            ],
            check=True,
        )
        s = subprocess.check_output([str(path)], text=True).strip()
    print(s)
    assert s == expected


def heawood():
    vertices = range(14)
    adj = [{v} for v in vertices]
    for i in range(7):
        for offset in (0, 1, 3):
            p = (i + offset) % 7
            adj[p].add(i + 7)
            adj[i + 7].add(p)
    assert all(len(a) == 4 for a in adj)
    for p in range(7):
        for q in range(p):
            assert len(adj[p] & adj[q]) == 1
    states = [
        (p, q, frozenset(adj[p] | adj[q]))
        for p, q in combinations_with_replacement(vertices, 2)
    ]
    seen = set(states)
    record = 0
    # Appending to the list visits all newly reached states before termination.
    for p, q, clean in states:
        for a in adj[p]:
            for b in adj[q]:
                visible = adj[a] | adj[b]
                now = clean | visible
                record = max(record, len(now))
                keep = visible | {v for v in now if adj[v] <= now}
                state = min(a, b), max(a, b), frozenset(keep)
                if state not in seen:
                    states.append(state)
                    seen.add(state)
    print(
        f"Heawood graph: {len(seen)} reachable states, maximum {record} clean vertices."
    )
    assert record == 10


if __name__ == "__main__":
    families()
    heawood()
