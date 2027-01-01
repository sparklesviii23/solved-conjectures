# 573 · Rectangular Quoridor - The 4 × 7 board with seven walls per player

**Status** · Proved by a finite winning strategy

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Strategy (ZIP)](strategy.zip) · [Checker](check.cpp) · [Lean](Proof.lean) · [Verification log](verification.txt)

The first player wins under [Slatton’s rectangular rules](https://github.com/grantslatton/quoridor-solving/blob/fe2a222f474c55e811c946594bbf7c62d90daa81/README.md) with the [specified initial state](https://github.com/elder-plinius/V3R1T4S/blob/main/known-unknowns/graphs-games-automata/quoridor-4x7-7-walls-exact.md). The opening is the horizontal wall $H(4,1)$, blocking the edges from row 4 to row 5 in columns 1 and 2, using zero-based coordinates.

The [strategy](strategy.zip) has 304,779 wall layouts and 9,210,686 nonterminal entries. Each first-player turn specifies one move. All 14,608,252 second-player replies are checked. Every nonterminal transition decreases the pair consisting of the remaining total wall supply and the local rank, ordered lexicographically. Every terminal transition reaches the first player's goal. The longest play under the recorded choices takes 59 individual turns, including the opening. The minimum possible worst-case duration is not determined.

## Verification

The verifier extracts the binary records from the ZIP into a temporary directory. Run the following command using Python 3.10 or later and a C++17 compiler.

~~~sh
python3 verify.py
~~~

The checker independently reconstructs the board, tests routes by breadth-first search, and enumerates moves. It then verifies closure and decreasing ranks, and computes the longest play by dynamic programming. The verification script also checks rejection of three mutations of the opening record. The article gives the complete binary format.

The optional command below regenerates the certificate with [solve.cpp](solve.cpp) and [strategy.cpp](strategy.cpp). It requires Clang on a little-endian POSIX system and approximately 13 GB of temporary storage.

~~~sh
python3 verify.py --full
~~~

The full run first checks first-player win indicators 0, 0, 1, 0 at equal supplies zero through three. It then solves the seven-wall case and compares the regenerated strategy byte for byte.

## Calibration

The [calibration driver](calibrate.py) runs the producer and a [separate grid calculation](calibrate.cpp) on seven published positions. The grid calculation uses ordinary cell adjacency lists, no reflection reduction and explicit enumeration of pawn successors. At the symmetric initial position, exchanging players and reversing row order converts a second-player win into a win for the first pawn with the second pawn to move. Failure of both winning tests implies a draw. Both implementations reproduce the following outcomes.

| Width | Height | Walls each | Outcome |
|---:|---:|---:|---|
| 2 | 3 | 0 | Player 2 |
| 2 | 3 | 1 | Player 1 |
| 4 | 3 | 0 | Player 2 |
| 4 | 3 | 3 | Player 1 |
| 4 | 7 | 2 | Player 1 |
| 4 | 7 | 3 | Player 2 |
| 8 | 3 | 3 | Draw |

Run the following command using Clang. The [calibration log](calibration.txt) includes checks of the start column, straight and blocked jumps, immediate goals, collisions, crossing and route loss. The calibration is a separate check. The seven-wall proof uses the ranked certificate directly.

~~~sh
python3 calibrate.py
~~~

## Formal verification

The [Lean proof](Proof.lean) treats the move relation after retaining the chosen first-player action and all second-player replies. If all reachable nonterminal nodes have a continuation and every edge strictly decreases a natural-number bound, induction gives a win within that bound. The file also proves descent of the rank $256(14-w)+h$ on wall and pawn moves. The [checker](check.cpp) validates the finite board records and computes the sharper bound of 59 by longest-path evaluation.

Run [bash verify.sh](verify.sh) with Elan, Python 3.10 or later and Clang. It repeats the seven controls, checks the certificate, regenerates it from scratch, compares every byte and compiles the Lean file.
