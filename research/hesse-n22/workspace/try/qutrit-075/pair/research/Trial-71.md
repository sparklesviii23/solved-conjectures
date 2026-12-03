# Targeted trial at visibility \(71/100\)

The trial covered \(m\in[101/250,41/100]\), centered at \(m=407/1000\). The numerical LP used the exact-discount Givens portfolio, the adaptive normal-column rule, span tangents and ratio facets with the pinching spread bound. It used ten probability intervals, nine trace intervals, two subdivisions for each row coordinate, and the positive-part correction for decreases in the conditional multiplier. The sampled LP ended with row margin \(0.0005\) and minimum sampled pair slack approximately \(1.05\times10^{-5}\). [Numerical log](strongest_71_404_410.log)

The rational replay rejects the rounded table at node pair \((0,0),(6,9)\), including at the largest permitted first-potential pad \(3/20000\). The last local test in the focused replay has
\[
 x=\frac{7591308592146759}{10^{16}},\quad
 y=1-x,\quad
 z=\frac{35868221803043467983452946247}{161905417050000000000000000000}.
\]
The exact local test value is below \(-1/2500000\). The focused replay records the full rational value and the local interval. A smaller pad decreases the local pair slack because both first potentials enter the slack with coefficient \(-1\). [Exact local replay](locate_71_largest_pad.log)

    PAIR_DIAGNOSTIC_PAD=3/20000 python3 -B locate_71_rejection.py

This rejection concerns a fixed rational table and its sufficient inequalities over the relaxed local domain. The numerical fit and this rational rejection leave the \(71/100\) interval unproved.
