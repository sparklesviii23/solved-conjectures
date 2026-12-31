# 553 · OEIS A393927 - Divisor takeaway after 125

**Status: Proved by exact computation**

The first losing start after 125 is **130**. Starting from the integers 2 through $n$, each move removes a present integer and all its remaining divisors. The last player to move wins.

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Opening values](values.txt) · [Verification log](verification.txt)

| $n$ | Grundy value | Winning first moves |
|---:|---:|---|
| 126 | 38 | 27, 36, 45, 95, 105 |
| 127 | 39 | 66, 81, 96 |
| 128 | 2 | 37, 41, 105, 112 |
| 129 | 2 | 37, 41, 43, 105, 112 |
| 130 | 0 | None |

## Reduction

Every multiple of a surviving integer also survives. The remaining numbers up to half the starting maximum therefore determine which larger numbers still have divisors below them. The other larger numbers are isolated moves and contribute only their parity. A second split at one quarter leaves a matching among the numbers between one quarter and one half.

The [bottom-up computation](indexed.cpp) evaluates 290,584,567 entries at 130. Every one of the 129 first moves leaves positive value. A [separate recursion](openings.md) verifies that 36, 96, 112 and 112 leave zero at the four preceding starts. These witnesses establish minimality.

## Verification

Run `bash verify.sh` with Elan, Python 3 and a C++17 compiler supporting unsigned 128-bit integers. [The checker](verify.py) compares every opening with unrestricted recursion through 24 for the supported range starting at 8. It recomputes all 635 opening values at 126 through 130. [Proof.lean](Proof.lean) checks the common-multiple and parity lemmas.

The source is Zhao Hui Du’s [OEIS A393927](https://oeis.org/A393927). The [archived entry](https://github.com/oeis/oeisdata/blob/49c4e1efc854328d3fa5704218cf8a50cf9d97fa/seq/A393/A393927.seq) gives the first ten terms, ending at 125.
