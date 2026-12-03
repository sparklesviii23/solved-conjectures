# Clipping and switching a fixed-default pair draw

Fix a default \(d\) of minimum trace \(m\) and use the unconditional
optimized pair sampler. Write \(g=1-x_{ij}\), \(a=s_i p_{ij}\), and
\(b=s_j p_{ji}\). For \(g>0\), let \(N\) be the projector onto the
common normal, and let
\[
Q=\tfrac12\left[a+b-\sqrt{g(a+b)^2+x_{ij}(a-b)^2}\right].
\]
The defaulted draw has surplus
\[
D=\alpha(s_i+s_j+m)-Q/g-\operatorname{tr}(A_d N),
\qquad \alpha=(1-v)/3.
\]
The pair draw has zero mass at \(g=0\). For positive \(g\), omitting
it improves its contribution, scaled by \(g\), by at least \(Q-C\),
where \(C=\alpha g(s_i+s_j+m)\). This follows from
\(\operatorname{tr}(A_d N)\ge0\).

The normal complement to \(P_i\) and the second line of the ray plane
give \(\operatorname{tr}(A_i N)=s_i-a/g\). Switching the normal's output
from \(d\) to \(i\) therefore improves the surplus scaled by \(g\) by
at least \(a-g[(1-\alpha)s_i+\alpha m]\). The corresponding bound for
reporting \(j\) uses \(b\) and \(s_j\). Write
\[
G=\max\{0,\ a-g[(1-\alpha)s_i+\alpha m],\
             b-g[(1-\alpha)s_j+\alpha m]\}.
\]
Choosing the original draw, a switched draw, or omission gives the
improvement \(\max(G,Q-C)\). This choice treats both corrections as
alternatives on the same draw. It replaces the plane charge by
\[
Q_{\mathrm{charge}}=Q-\max(G,Q-C)=\min(Q-G,C).
\]
The unconditional surplus lower bound is consequently
\[
2\alpha-vm/3-3\sum_{i<j}w_iw_j Q_{\mathrm{charge},ij}.
\]
The fixed-default normal baseline remains in the sum. A positive
unnormalized surplus guarantees a positive-mass retained strategy.
Normalizing by its mass preserves the sign.

The modified charge increases monotonically with \(Q\), so the outward
upper rational enclosure of \(Q\) can be used directly. On the seven
Gate 0 fixtures the correction vanishes for the central obstruction and
both Hesse inputs. The four off-Hesse inputs have unconditional surplus
gains between \(1451212/10^8\) and \(4031523/10^8\), using outward
rounding. The amended fixed mixture stays positive on all seven.

On the exact seven-atom virtual measure, the unconditional bonus is at
least \(899579/50000000\). Its weight in the Gate 0 mixture is \(1/200\).
The amended virtual surrogate remains in
\([-49127/20000000,-122817/50000000]\). That computation is a diagnostic
of the surrogate on the same nonphysical pair measure. It adds no
certified trace interval. [Exact diagnostic](draw_filter.py)
