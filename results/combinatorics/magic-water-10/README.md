# 557 · Water retention on Artmeier’s 10 × 10 magic square

**Status: Proved by construction, independently verified**

Andreas Artmeier’s [post-contest entry of 15 December 2026](https://azspcs.com/Contest/MagicWater/FinalReport) retains **2,272 units**. It exceeds James J. Youlton’s 2010 result of 2,267 by five units. This entry verifies Artmeier’s construction. The exact maximum is a separate question.

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Square](artmeier.txt) · [Lean proof](Proof.lean) · [Verification log](verification.txt)

## Construction

```text
  1  40  67  63  84  85  57  70  34   4
 50  68  15  96  25  23  92  16  71  49
 66   7  99  32  48  44  28 100  12  69
 59  89  35  30  43  33  38  29  87  62
 86  10  37  39  52  64  26  47  88  56
 58  90  27  24  60  46  22  98   8  72
 73   5  94  45  18  19  95  13  82  61
 54  77  42  91  17  97  11  31   6  79
 55  78  14   9  93  20  83  21  81  51
  3  41  75  76  65  74  53  80  36   2
```

The [contest rules](https://azspcs.com/contest/magicwater) require one copy of each integer from 1 to 100. Every row, column and both main diagonals have sum 505. Water moves only across shared sides and drains from the outer boundary.

For a cell $p$ of height $h(p)$, let $s(p)$ be the minimum over paths from $p$ to the boundary of the maximum height along the path, including the endpoints. At level $z$ an escape path below $z$ exists exactly when $s(p)<z$. Consequently the depth is $s(p)-h(p)$. The verifier computes $s$ by propagating the least possible path maximum from the boundary. An independent pass floods the boundary component of the cells below every integer level from 1 through 100. It counts the unreached low cells and checks the result at each of the 100 locations.

## Certificate

The first array in the output gives candidate spill heights $L(p)$. Every boundary cell satisfies $L=h$, every cell satisfies $L\ge h$, and each cell with $L>h$ has all four neighbors at level at least $L$. On every path to the boundary, levels therefore cannot decrease before the path first meets a cell with $L=h$. The height at that cell is at least the starting level. This proves $s(p)\ge L(p)$.

For the converse, mark the boundary and repeatedly mark any cell with a marked neighbor whose level is at most its own. Every cell becomes marked. Reading the marks in reverse order gives each cell a path of nonincreasing levels to the boundary, so $s(p)\le L(p)$. This certifies the listed levels without relying on the procedure that generated them.

| Spill height | Wet cells | Sum of ground heights | Volume |
|---:|---:|---:|---:|
| 66 | 1 | 7 | 59 |
| 67 | 1 | 15 | 52 |
| 69 | 1 | 12 | 57 |
| 70 | 1 | 16 | 54 |
| 72 | 1 | 8 | 64 |
| 73 | 1 | 5 | 68 |
| 74 | 1 | 20 | 54 |
| 75 | 3 | 65 | 160 |
| 79 | 5 | 82 | 313 |
| 84 | 28 | 961 | 1,391 |
| **Total** | **43** | **1,191** | **2,272** |

Each contribution equals the spill height times the number of wet cells minus the sum of their ground heights.

## Verification

Run `bash verify.sh` with Elan and Python 3. The [Python checker](verify.py) compares the minimax and level-set computations cell by cell. The [Lean proof](Proof.lean) checks the concrete grid, the spill heights, the marking rounds and the volume. The theorem `MagicWater.characterization` proves that a path to the boundary through cells of height at most $z$ exists from $p$ exactly when $L(p)\le z$. The replay also compares both printed arrays in the paper with the data in Lean.
