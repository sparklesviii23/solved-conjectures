# Finite scaling and the capacity constraint

(c) 2026 Vlad-Andrei Pomirleanu

The two requested inequalities cannot hold for every admissible input. Let the order be 16 and each capacity be 0.5. Use zero-based indices. In each eight-channel vector set the first four entries to 1 and the last four to 0.001 before an index cut. Exchange the halves after the cut. Use cuts 8 and 12 in the two factors. Use unit spatial weight. Assemble the five offsets with opposite signs in the two factors. Zero extension gives the specified rank-40 packets.

Write $B=\operatorname{diag}(r)K\operatorname{diag}(c)$ after four rounds with initial column multipliers one and denominator regularizer $10^{-8}$. The final column update controls column sums. It does not impose the row constraint. Row 6 of $S=(B+B^\top)/2$ has mass above 0.5198. A matrix with maximum entry discrepancy below $10^{-6}$ from $S$ has row mass above $0.5198-16\cdot10^{-6}>0.500001$. Thus even a different arithmetic implementation cannot meet both requirements. The integer interval certificate in the tests encloses the real arithmetic result.

For the approved primary operator set $t_i=\min(1,u_i/(\sum_j S_{ij}+10^{-8}))$. Multiply both factors by $t$ rowwise. Then $S'_{ij}=t_i S_{ij} t_j$ is symmetric and nonnegative. For every row, $\sum_j S'_{ij}\le t_i\sum_j S_{ij}\le u_i$. Matrix-vector actions still take linear work at fixed rank. This bound permits unused capacity. It does not imply equality of the marginals or a doubly stochastic matrix. The primary comparison uses the same projection on the explicit dense matrix. The uncapped result remains a negative control. The strict comparison uses maximum absolute entry error below $10^{-6}$. The integer interval certificate is in [the replay tests](tests/test_certificate.py).

The hinge test uses two prescribed distances and an independent quadratic constraint. It establishes a reversal of the preferred state in this example. It does not prove that learned coordinates will recover any particular pair.
