# Common default and continuous trace multipliers at 3/4

**Exploratory computations, 2026-12-12.** Both extensions lost the sampled margin. These are failed searches, with no rigorous ceiling for either family and no counterexample. They use the [contact reduction](../qutrit-joint-envelope/Result.md), [pair features](../qutrit-cost-colors/Result.md) and normalized mean trace one.

## Common default cost

Write W for a minimum cost divided by its trace m. For two ray projectors X and Y define d=tr(WX), e=tr(WY), and c=Re tr(WXY). In addition to the usual row identities we have
\[
 \sum_{j\ne i}p_j (e,c)=(1/3-p_i d,(1/3-p_i)d).
\]
We can also multiply the fixed-pivot mass, overlap, count and trace sums by d. Summing over i gives mean d equal to 1/3.

In the plane of the rays choose real representatives \((1,0),(\sqrt{x},\sqrt{1-x})\). The two compressed costs are scalar multiples of their respective perpendicular rays. The real part of compressed W has three parameters. Its remaining diagonal entry is fixed by trace. For coincident rays take any plane containing the ray. Test a normal column with a label chosen from these three, and every **real** rotation on the plane with any two of the three labels. If the plane matrices have trace t and vector b=(diagonal difference, twice the real off-diagonal), then their minimum summed cost under rotation is \((t_1+t_2-\|b_1-b_2\|)/2\). This yields a second-order cone separation problem in five variables. Restricting to these rotations is valid as a necessary condition on losing tuples.

At m=.4 the [HiGHS](../qutrit-shared-min/min.log) and [Clarabel](../qutrit-shared-min/sc.log) runs both lost the margin. A larger test imposes the ternary and binary constraints on the three contact costs and a common positive matrix of trace m. It allows polynomial contributions contracted with that matrix, reducing to the same pair features after summing out the third label. It also [lost its sampled margin](../qutrit-shared-min/f.log). The solver does not enforce a fixed common null ray for the default across the relaxed local tests.

## Continuous multipliers

On each ordered triple multiply the first 35 potential terms by either of the first two traces, and the final eight of those by the third trace as well. Include scalar terms independent of costs. The last multiplication sums to a factor \(1-ps-qt\). See [unequal-weight contraction check](moment.log). This adds continuous dependence on the traces. With \(m\le s_j\le10m\), the necessary cone conditions for the three losing costs remain necessary after multiplying all costs by \(s_j-m\) or \(10m-s_j\). Retain the positive semidefinite moment matrix of \((1,s_1,s_2,s_3)\) and the nonnegative products of the bound slacks. The sampled cone program allows convex combinations of such scaled moments and other relaxations. The [full run](l.log) and a [lighter seeded variant](s.log) lost their margin. The latter uses fewer scaled constraints and a different pair grid. Solves without a successful solver status are skipped. All these fits are floating point.

## Replay

From this directory use Python with NumPy, SciPy, highspy and Clarabel.

~~~sh
export PYTHONPATH=../qutrit-cost-colors:../qutrit-distinct-triples
(cd ../qutrit-shared-min && SAVE=min python shared.py .4 5 11 20 && SAVE=sc python sc.py .4 5 11 15 && SAVE=f python wtrip.py .4 5 11 15)
python moment.py
SAVE=l python lift.py .4 6 418 12
SAVE=s STYLE=lite python seed.py .4 5 418 16
~~~
