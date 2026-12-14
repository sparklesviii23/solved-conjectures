# 78 · Power maps on finite groups with isomorphic functional digraphs

**Fernandes et al. (2026), Problem 6.1**

[Question](problem.md) · [Written proof](paper.pdf) · [Source file](paper.tex) · [Check](verify.py)

The question asks whether a separate bijection for each integer power can exist when no bijection preserves all powers. This separates the group relations $\sim_5$ and $\sim_2$.

Yes. For each positive integer $m$, the proof gives a pair of groups of order $225\cdot31^{8m}$ and exponent $465$. For each integer power, the two maps have the same cycle and preimage counts. A single bijection for all powers would preserve a graph that is connected for only one group.

The [PowerMaps project](https://github.com/yachi/lean-playground/tree/main/LeanPlayground/PowerMaps) already reports a solution of order 288. This note gives a different family. No priority is claimed. External review is pending.

Run **sh verify.sh** with Python 3 to compare the counts for the first two pairs. The check uses coordinate supports. The proof covers all positive integers $m$ and uses no computed values.
