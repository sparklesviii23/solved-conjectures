# Final proof audit: A392215, total cycles

Original statement: Riedel, https://combinatorialsums.risc.jku.at/papers/dcs-statB.pdf,
Section "A conjecture". Conditioning is uniform among all n-permutations whose
represented sizes are an initial interval, not uniform over choices of interval.

The proof passes audit. The marking B_m(z,w) counts exactly the repeats J=C-M,
because each size j required to appear once has weight w z^j/j removed;
the factorial (l+1)! then counts permutations with l+1 indistinguishable
cycles of that size. The denominator bound is unmarked and valid in all
triangular residues: at m=K one extra cycle of size r lies in [1,K] if
needed. For m>=K/2 and w=2 the bound normalized by the full probability
denominator gives E[2^J 1_{M>=K/2}] <= 2K^2 exp(O(K/log K)) uniformly.
The discarded event M<K/2 has probability exp(-Omega(K log K)), and
J<=n, so its expected contribution is negligible. Thus E C=K+O(K/log K)
and the conjectured leading constant is sqrt(2). The fixed-minus/surplus
tails in that argument combine to show for sufficiently large absolute A
that both |C-K| and |M-K| are at most A K/log K with probability
1-exp(-Omega(K/log K)). No exchange of limits with conditioning is used.

Exact brute-cycle replay equals both marked counting products for all
permutations through n=8. The asymptotic proof does not depend on this
finite test. No Lean claim or priority claim.
