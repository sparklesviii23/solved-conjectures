# Seventeen-Column Tetris

**Proved, with sharp constant.** [Robert Hochberg's conjecture after Theorem 4](https://arxiv.org/pdf/1403.6730#page=5) says the least number (M(9,n)) of unfilled cells when packing T-tetrominoes in a $9\times n$ rectangle is at most $\lfloor n/17\rfloor+6$ for every $n\ge2$. The bound is attained at (n=14) and infinitely often. The code also verifies all three companion bounds after Theorem 5, for widths 5, 7 and 11. The unrestricted gap cap is a different question.

[Proof and exact recurrence](PROOF.md) · [Python verifier](verify.py) · [Recorded output](verification.txt) · [Research updates](RESEARCH-LOG.md)

Replay: `python3 verify.py` (Python standard library only). This is an all-length proof using a finite exact computation and induction, not empirical verification up to a cutoff. The title is a descriptive nickname. No earlier resolution of these fixed-width bounds surfaced in our search; no priority or peer-review claim.
