# A swapped bound at the universal visibility

**Exact analytic result.** Adopt the setting and notation of the [active-basis lemma](../qutrit-active-pairs/Result.md). At an endpoint \(29/40\le v\le3/4\), the same contact system satisfies, for each j,
\[
 \sum_i p_i\operatorname{tr}\big((C_j-C_i)^2S_i\big)
 \le v^2\left(s_j^2/3+\sum_i p_i s_i\operatorname{tr}(A_jP_i)\right).
\]
This supplements inequality (2) there. The smaller of the two bounds applies. This is a necessary condition at an endpoint, with no visibility improvement asserted from it.

**Proof.** In an active basis \(u_a\) labelled \(i_a\) let \(x_a=d_{ja}\) be the cost increase from changing a to j. For columns a and b write \(A=d_{i_a b}\), \(B=d_{i_b a}\). All these quantities are nonnegative. By stationarity on the two-column plane the matrix entries
\(\langle u_b,(C_j-C_{i_a})u_a\rangle\) and
\(\langle u_a,(C_j-C_{i_b})u_b\rangle\)
are conjugate. The plane inequality of the linked proof, applied in both orders, bounds their common squared modulus by
\[
 x_ax_b+\min(x_aB,x_bA)
 \le x_ax_b+\sqrt{x_aB x_bA}
 \le x_ax_b+(x_a A+x_b B)/2 .
\]
Add their contributions for unordered pairs and include the diagonal squares. Since \(\sum_b d_{i_a b}=v s_{i_a}\) with \(d_{i_a a}=0\), this gives
\[
 \sum_a\|(C_j-C_{i_a})u_a\|^2
 \le (\sum_a x_a)^2+\sum_a x_a\sum_{b\ne a}d_{i_a b}
 =v^2 s_j^2+v\sum_a x_a s_{i_a}.
\]
In the active mixture the sum of all projectors assigned to i has expectation \(3p_i S_i\). Use \(\operatorname{tr}((C_j-C_i)S_i)=v\operatorname{tr}(A_jP_i)\), average the display and divide by three. This proves the claimed bound.
