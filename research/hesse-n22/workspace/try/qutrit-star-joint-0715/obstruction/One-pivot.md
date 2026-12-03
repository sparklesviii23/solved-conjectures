# A trace-only guarantee without an empty gap between trace levels

At \(143/200\), suppose some contact label \(j\) satisfies
\[
 E=\sum_{i\ne j} w_i(s_i/m-1)\le7/100 .
\]
Then the tuple passes for every geometry and every admissible \(m\). The traces of the other labels can differ independently. This covers in particular every profile with one exceptional high trace and all other traces equal. The test can be performed by choosing the label with the largest value of \(w_i(s_i/m-1)\).

Use the definitions of the fivefold proof. Under binary failure, plant \(P_j\) and simulate the projected POVM in the perpendicular plane at qubit visibility \(q\), keeping the original labels. Write \(b=w_j\), \(r=s_j/m\), and \(d=1/m-1\). The distinguished label has zero plane effect. Binary failure gives \(\operatorname{tr}(A_iP_j)/m\le1-2\alpha-\alpha r+(1-2\alpha)(s_i/m-1)\). Using \(\sum_{i\ne j}w_i x_{ij}=1/3-b\) and \(0\le x_{ij}\le1\) in the low-plane score yields
\[
 S/m\ge\alpha r+2(\alpha-\beta)-q(1-2\alpha-\alpha r)(1-3b)-3q(1-2\alpha)E .
\]
In particular the argument does not bound every other trace separately. The one scalar \(E\) controls their contribution. By normalization \(b(r-1)=d-E=t\). Substitute \(r=1+t/b\); the two terms \(3qvb+\alpha(1+q)t/b\) sum to at least their geometric mean times two. Thus
\[
 S/m\ge3\alpha-2\beta-qv-3q\alpha t+
 2\sqrt{3qv\alpha(1+q)t}-3q(1-2\alpha)E.
\]
For the inherited middle interval, \(1/(33/50)-1-7/100\le t\le1/(8/25)-1\). The lower bound with \(E\) replaced by \(7/100\) is concave in \(t\). The standalone verifier squares two positive rational comparisons at the endpoints and obtains a surplus larger than \(87m/10000\) throughout. The inherited tails prove the remaining \(m\). This auxiliary scalar check is independent of the main archive.

[Standalone verifier](one_pivot.py) · [Planted qubit score identity](Fivefold.md)
