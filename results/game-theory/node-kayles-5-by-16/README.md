# 552 · Node Kayles - The 5 × 16 grid

**Status: Proved** for the $5 \times 16$ board.

The second player wins under optimal play. The Sprague–Grundy value of the full board is zero. This settles the $5 \times 16$ instance of [Conjecture C, N6](https://github.com/yuzhouren2000/nodekayles/blob/b8e1253a32176108157d4261ca2b5983e45a80eb/RESULTS.md#L220-L237). The general conjecture remains open.

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Opening replies](replies.txt) · [Certificate](proof.gz) · [Verification log](verification.txt)

## Proof

A move removes the chosen cell and its orthogonal neighbors from the playable set. The player without a legal move loses. A position has value zero exactly when no move leads to zero. Disconnected components combine by bitwise exclusive or.

Reflections reduce the 80 openings to 24 classes. Each has a legal reply to a zero position. For example, the reply to $(1,1)$ is $(2,8)$ with coordinates starting at one. The paper lists all 24 replies. The certificate checks the continuations recursively.

The [search](generate.cpp) visited 155,160,870 connected shapes. The [independent checker](check.cpp) accepted 2,176,681 equalities and 23,627,947 inequalities. [Proof.lean](Proof.lean) establishes soundness of the inference rules under the mex, symmetry and disjoint-sum identities. The C++ checker handles the board and certificate.

## Verification

Run `bash verify.sh` with Elan, Python 3, gzip and a C++17 compiler supporting unsigned 128-bit integers. Run `bash verify.sh --rebuild` to repeat the search and compare its output byte for byte. The full search uses a 4 GiB table plus memory for certificate construction.

The stored stream uses a reversible byte filter before gzip. The selected component index is XORed with the first largest component index. Each auxiliary component value is XORed with the last value in a 65,536-entry table indexed by the low 16 bits of the mixed shape key. The table starts at zero. A collision changes compression only. Every decoded assertion is checked. The raw stream has 481,388,011 bytes.

[Generation log](generation.txt) · [Small-board checks](verify.py) · [Replay script](verify.sh)
