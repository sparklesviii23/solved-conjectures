# All pairs of length-three forbidden patterns

For an integer threshold \(r\ge0\), count a drop from \(a\) to \(b\) when \(a-b>r\). The variable \(t\) marks the number of such drops. Write \(P_n(t)\) for the counting polynomial and \(F=\sum_{n\ge0}P_n(t)x^n\). In all cases \(P_0=1\).

Reverse-complement reverses the order of the adjacent differences and preserves their values. It maps the patterns accordingly. The nine representatives below and in [the first proof](proof.md) therefore cover all fifteen unordered pairs. Several block descriptions and the \(r=1\) specialization are in [Elizalde–Rivera–Zhuang, Sections 3 and 4](https://arxiv.org/html/2408.15111v2). The classification here gives the distribution at each threshold for these pairs.

## 123 and 132; 132 and 213

Use the composition rules in the first proof. At \(r=0\), a block of size \(a\) in the first class adds \(\max(a-2,0)\) internal descents in addition to the boundary drops. The blocks in the second class increase, so the boundary rule already counts every descent.

## 213 and 231

Each entry is the maximum or minimum among unused entries. A non-extreme entry has both a smaller and a larger entry to its right, which gives one of the forbidden patterns. The converse follows by the same test. Thus \(n-1\) binary choices determine the permutation. When \(r=0\), each maximum choice gives one descent, so \(P_n=(1+t)^{n-1}\) for \(n\ge1\).

For \(r\ge1\), successive maximum choices make a drop of 1, and minimum choices do not start a drop. A maximum followed by a minimum at positions \(i,i+1\) gives a drop of \(n-i\). A maximum at the penultimate position also has drop 1. For \(n\ge2\) it follows that only the first \(m=\max(1,n-r)\) choices matter. The number of words of length \(m\) with \(k\) transitions from maximum to minimum is \(\binom{m+1}{2k+1}\): prepend a minimum and append a maximum and choose the \(2k+1\) switch locations. Thus
\[
[t^k]P_n=2^{n-1-m}\binom{m+1}{2k+1}.
\]
The remaining case is \(P_1=1\).

## 213 and 312

These patterns forbid a letter with larger letters on both sides. Consequently the part before the maximum increases and the part after it decreases. Conversely every permutation of that form avoids the pair. The subset after the maximum is encoded by a list of positive gaps starting at the maximum, with total at most \(n-1\). Each gap contributes \(t\) precisely if it exceeds \(r\), and the unused distance down to 1 is an arbitrary nonnegative remainder. The generating function is
\[
F=1+\frac{x}{1-2x-(t-1)x^{r+1}}.
\]
Indeed the single-gap series is \((x+(t-1)x^{r+1})/(1-x)\); multiply the list series by \(x/(1-x)\) for the minimum length and the remainder.

## 231 and 321

Reverse the permutations that avoid 123 and 132. The blocks are now increasing in value from block to block; each has its largest letter first and the other letters increasing. A block of size \(a\ge2\) has exactly one drop of \(a-1\). There are no boundary drops. The block series is \((x+(t-1)x^{r+2})/(1-x)\); summing all compositions gives \(F=(1-x)/(1-2x-(t-1)x^{r+2})\).

## 231 and 312

The segment ending at 1 decreases: an ascent before 1 would give 231. Also every letter before 1 is smaller than every letter after 1, since a violation gives 312. Induction therefore gives a sequence of decreasing consecutive-value blocks with increasing block intervals. Conversely triples crossing a block boundary have first value smaller than last, and triples inside a block decrease; neither type is forbidden. Every descent drops 1, so \(P_n=(1+t)^{n-1}\) for \(r=0\) and \(P_n=2^{n-1}\) for \(r\ge1\), for each \(n\ge1\).

## 123 and 231

Write the permutation as \(\sigma\,1\,\tau\). An ascent in \(\sigma\) gives 231 with 1; an ascent in \(\tau\) gives 123 with 1. Thus both parts decrease. A letter of \(\sigma\) strictly between two values in \(\tau\) gives 231. It follows that \(\tau\) is empty or a decreasing interval of \([2,n]\). Conversely \(\sigma\,1\) and \(\tau\) are decreasing, which excludes 123, and a 231 spanning them would require a letter strictly between two values of that interval.

For \(r\ge1\), the only possible qualifying drop is the jump over a nonempty interval \(\tau\), of size \(|\tau|+1\). It occurs when \(\max\tau<n\) and \(|\tau|\ge r\). This gives \(P_n=1+\binom{n}{2}+(t-1)\binom{\max(n-r,0)}{2}\) for \(n\ge1\). For \(r=0\), the empty interval contributes \(t^{n-1}\) and each of the \(\binom n2\) nonempty intervals contributes \(t^{n-2}\); omit the second term for \(n=1\).

## 132 and 321

Reverse the preceding class. Its only possible descent is the reversed boundary between 1 and the maximum \(b\) of the nonempty interval. Its size is \(b-1\), with \(b-1\) choices for the lower end of that interval. Hence \(P_n=1+\binom n2+(t-1)\left[\binom n2-\binom{\min(n,r+1)}2\right]\), for \(n\ge1\).

## 123 and 321

Erdős–Szekeres implies that no length greater than four occurs. At length one there is one permutation; at length two both permutations occur. The lists at lengths three and four are, respectively, \(132,213,231,312\) and \(2143,2413,3142,3412\). Counting their drops gives:

| Length | \(r=0\) | \(r=1\) | \(r=2\) | \(r\ge3\) |
| --- | --- | --- | --- | --- |
| 1 | \(1\) | \(1\) | \(1\) | \(1\) |
| 2 | \(1+t\) | \(2\) | \(2\) | \(2\) |
| 3 | \(4t\) | \(2+2t\) | \(4\) | \(4\) |
| 4 | \(2t+2t^2\) | \(1+2t+t^2\) | \(2+2t\) | \(4\) |

The enumeration at lengths three and four can also be replayed by direct pattern testing in [verify_all.py](verify_all.py). The case split and bijections, rather than the finite replay, give the all-length result.
