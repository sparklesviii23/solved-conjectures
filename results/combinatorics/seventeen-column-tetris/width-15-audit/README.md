# The missing 15 × 34 T-tetromino exception

Follow-up to Seventeen-Column Tetris (ledger #53). The minimum numbers of
uncovered squares are **6 at 15 × 34** and **2 at 13 × 26**.
These are fixed-board results, not a resolution of the asymptotic gap cap.

Both [Hochberg's 2015 journal Theorem 7](https://arxiv.org/pdf/1403.6730#page=6)
and [arXiv v2 Theorem 7](https://arxiv.org/pdf/1403.6730v2#page=12) predict 2 at
15 × 34: length 34 is not in either width-15 exception list. For 13 × 26 it
is the **journal** which lists 26 among the six-gap exceptions; arXiv v2
omits it and correctly implies 2.

## Exact lower and upper bounds

The number of uncovered squares in any packing is congruent to the area
modulo 4. Both boards have area 2 modulo 4. The explicit packings in
`replay.cpp` reach six holes on the first (126 tiles) and two on the second
(84 tiles). Only the first board needs an additional lower-bound argument.

For the first board, process cells in column-major order. At a given
position a state records the already occupied unprocessed cells and the
least number of uncovered processed cells among histories with this
occupancy. At an occupied cell move on. At an empty one either mark a
hole or place any rotation of the T whose first cell is this cell. A tile
must stay within the board and avoid occupied cells. The four rotations
are generated from a center and three of its four axial neighbours.
This enumerates every possible packing by induction: in any final packing
extending the history, the first free cell belongs either to no tile,
or to a tile having that cell as its first cell. Conversely, each
transition extends a valid partial packing. Future choices depend only
on the occupancy state, so retaining the least hole count loses no
feasible completion. Discard states exceeding two holes. The state set
is empty after column 34, so there is no packing with two holes.

In each witness string, digits 1–4 specify the shape to place at the
first uncovered cell of its column, and 5 marks that cell as a hole.
`Witness.lean` checks both explicit upper witnesses with compiled Lean decision procedures;
it does not formalize the exhaustive lower bound. The lower bound is
the recurrence argument and exact C++ computation.

## Reproduce

```sh
g++ -std=c++17 -O3 -Wall -Wextra -pedantic replay.cpp -o replay
./replay
lean Witness.lean
```

Compile without `-DNDEBUG`, since the certificate checks use assertions.
The replay keeps at most three adjacent columns in a 64-bit frontier mask
and is intended for the fixed dimensions in this note.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../README.md#ledger)
