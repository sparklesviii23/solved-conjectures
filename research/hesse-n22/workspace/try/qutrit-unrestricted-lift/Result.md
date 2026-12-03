# Raising the unrestricted complex qutrit visibility

**Every finite complex qutrit POVM is projectively simulable at visibility 35401/50000 = 0.70802.** This raises the previous unrestricted guarantee of 177/250 by 1/50000. The lower bound at 3/4 and the sharper Hesse-optimality claim remain open.

The verifier checks 1,305 cells and 2,955,245 pair vertices across the 16 joining bands, plus the inherited tails. Each local polynomial check covers a continuous parameter region. These are certificate counts, not sampled physical measurements.

[Standalone verifier](verify_lift.pyz) · [Final replay](replay.txt) · [Ready-to-use next prompt](Next-prompt.txt)

Run `python3 -IS verify_lift.pyz` with the archive's path from any working directory. Its SHA-256 is `4bbe2212dd057b36fa68b996eb66ea961ff43a130a461968f1cd9c62d104135f`. The build can be reproduced from this directory with `python3 -B build_lift.py 0.70802 verify_lift.pyz final-coefficients.json`.

The previous unrestricted certificate established 177/250. Reusing its rational coefficients at 708001/1000000, after extending the last trace knot where needed, already gives a strict improvement. All 13 changed middle bands, the three connecting bands and both inherited tails pass. The clean-directory fallback replay is in [fallback.log](fallback.log).

## What changes in a trace table

Use the contact reduction from the [previous proof](../qutrit-075/Result.md). The contact frame has at most nine positive weights, with normalized minimum cost trace m in [0,1]. A valid band applies to every physical tuple in its entire m interval. The outer proof handles arbitrary finite complex qutrit POVMs and retains their output labels. A certificate valid at a higher visibility can be used on its entire interval at a lower one.

For target v and band [l,h], the final trace knot must reach (3/(1−v)−2)h. The builder increases that knot wherever necessary. The unchanged verification modules recompute the active cells, the binary-failure domain, interpolation coefficients and continuum polynomial inequalities at the new v.

The coefficient called A at a table node is the constant term of a scalar lower plane. It is distinct from the Hermitian contact cost. Subtracting d from this coefficient strengthens that node's pair lower bound. A pair with endpoints n,k gains exactly d_n+d_k. A row at interpolation point (p,s) spends 3p(1−p) times its interpolated offset. Hence row capacity and pair deficit can be traded in the same units. The old rounded target did not exhaust this trade.

A uniform offset fails the proposed 0.70802 certificate on the distinguished-default band. The next proposal independently bounds how much each corner of a grid cell can move while satisfying its row constraints. Each cell has four corners, so a quarter of each individual allowance provides a joint starting adjustment. The row checker is rerun on the resulting rounded table. On the two trace-slope bands it is more effective to allocate offsets only to deficient pairs. For each failing pair inequality, search for a sufficient scalar addition. For a pair of different nodes allocate this addition according to their separately measured row capacities. For a self-pair each appearance pays half. At each node take the maximum of the assigned amounts. The two slope scans encountered 146 and 136 deficient node pairs. Any acceptance by the exploratory code is only a proposal. The packaged verifier reruns the original polynomial checks over the entire domain.

## Scope and reproducibility

The inherited tail archive proves both [0,0.352] and [0.625,1] at 0.71. Three other archived 0.71 bands join 0.548 to 0.630. The middle bands have closed endpoints and cover [0.352,0.549]. At the end of the replay, the driver takes the union of the intervals that actually passed and checks that it reaches from 0 to 1 without a gap. This is the step that turns the table checks into an unrestricted statement.

The archive uses only Python's standard library. Its eight mathematical checker modules and its nested tail verifier are byte-for-byte identical to those in the previous [0.708 archive](../qutrit-075/verify_qutrit_075.pyz). The outer driver, the target and the middle table data are new. A clean replay tests the bundle's operation. The mathematical argument uses the existing contact and table lemmas.

[Next research prompt](Next-prompt.txt) · [Coefficient search](node_offsets.py) · [Pair-specific repairs](repair_slopes.py) · [Build script](build_lift.py)
