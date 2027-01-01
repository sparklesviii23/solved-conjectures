# 602 · OEIS A334554 - Eulerian orientations of the cocktail party graph

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Fixed matching](fixed.py) · [All matchings](average.py) · [Table](table.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

Delete a fixed perfect matching from the complete graph on $2n$ labelled vertices. Orient each remaining edge so that every vertex has outdegree $n-1$. The counts include both directions under global reversal.

| Missing pairs | Eulerian orientations |
|---:|---:|
| 8 | 664008529599233636662656 |
| 9 | 44154789926557161417812838922624 |

## Prior data

The A334554 table reaches seven pairs. A297383 instead counts Euler tours. An orientation can support more than one tour.

[Andrew Howroyd, A334554](https://oeis.org/A334554) · [Archived definition](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A334/A334554.seq) · [Euler tours, A297383](https://oeis.org/A297383) · [Earlier terms](previous.txt)

## Enumeration

Delete one vertex at a time. Its residual score determines the required number of outward edges. In the first recurrence the partner is deleted next, and the remaining pairs are sorted together with their two scores. In the second recurrence the partner itself is a choice. The latter count includes every perfect matching and is divided by their number.

## Exactness and verification

Run [bash verify.sh](verify.sh) with Python 3.10 or later and Elan. Both recurrences use arbitrary-precision integers and agree through nine pairs. All seven earlier values are recovered.

The [Lean proof](Proof.lean) verifies the matching factors and the two fixed-matching counts from the all-matchings sums. The article gives the combinatorial proof. The enumeration is checked by execution.
