# 566 · OEIS A334497 - Maximum Rule 30 period at width 38

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Cycle records](census38.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

On a ring of 38 binary sites, the maximum eventual period of Rule 30 over all initial words is **16,180,362**. The word `0x63737e39f`, padded on the left with zeros to 38 bits, lies on a cycle of this length. The period is the least positive return time of the entire labelled word after any transient.

| Quantity | Value |
|---|---:|
| Binary words | 274,877,906,944 |
| Rotation classes | 7,233,642,930 |
| Quotient cycles | 23 |
| Labelled cycles | 52 |
| Periodic words | 45,970,484 |

## Prior data

N. J. A. Sloane's [OEIS A334497](https://oeis.org/A334497) asks for the maximum over all initial configurations. The [archived entry](https://github.com/oeis/oeisdata/blob/0e029532e66e236af80bf39da2be2c4e81e4493a/seq/A334/A334497.seq) supplies the [periods through width 36](previous.txt). A [separate computation at width 37](https://github.com/elder-plinius/V3R1T4S/pull/1230) gives 49,276,415. The [single-cell sequence](https://oeis.org/A334496) specifies a different initial condition.

## Enumeration up to rotation

Let $L,R$ shift bits cyclically to higher and lower positions. The update $f(x)=(Lx)\mathbin{\mathrm{xor}}(x\mathbin{\mathrm{or}}Rx)$ commutes with rotation. The [census](census.cpp) uses the least rotation of a word as its representative. For a nonconstant word this rotation begins with a longest cyclic run of zeros. The search compares every run start with at least three zeros when available, otherwise at least two when available, and otherwise every run start.

The recursive generator extends each binary prefix by distinct next bits. Thus no leaf repeats. Every emitted word is tested for minimality under rotation. The total agrees with Burnside's count

$$
\frac1{38}\sum_{a=0}^{37}2^{\gcd(38,a)}=7{,}233{,}642{,}930.
$$

These checks establish coverage. The census follows the quotient map from each unvisited representative and marks every visited class. A repeat on the current path gives a new cycle. A repeat from a previous path joins a component already classified.

## Labelled periods

On a quotient cycle of length $q$, let $m$ be the number of rotations of one word. Rotation equivariance makes this number nonincreasing under the update and hence constant around the cycle. After $q$ steps the word has rotated. The rotation has order dividing $m$ on this orbit, so the first labelled return $p$ satisfies $q\mid p$ and $p\mid qm$. All $qm$ words over this cycle have the same least period, giving $qm/p$ labelled cycles. The maximizing record has $q=425{,}799$, $m=38$ and $p=16{,}180{,}362$.

## Exactness and verification

The [independent cycle checker](witness.cpp) constructs an update table from the integer 30. It verifies all recorded first returns, rotation counts and distinctness of the quotient cycles. Exhaustiveness comes from the full census. The [Python checker](verify.py) enumerates all labelled words directly at widths 6 through 14 and compares the maxima with earlier terms through width 28 in the full replay.

The [Lean proof](Proof.lean) checks the Burnside sum and proves the totals and maximum of the supplied list. Completeness of that list and the dynamics are established by the computation and the written argument.

Run [bash verify.sh](verify.sh) with Elan, Python 3.9 or later and a C++17 compiler supporting the GCC or Clang bit-count builtins. The width-38 mark array occupies 1,617,046,240 bytes. CXX selects the compiler.

For a quick check, run `python3 -I verify.py` to verify all saved cycles and the small widths. Run `python3 -I verify.py --full` to regenerate the complete census without Lean.
