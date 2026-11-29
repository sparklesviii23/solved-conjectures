# The separate restricted-permutation count conjecture

Riedel's dcs-statA note (https://combinatorialsums.risc.jku.at/papers/dcs-statA.pdf,
p. 3) suggests growth n! times exp(-1.218 n^(2/3)), subject to lower-order
terms in the exponent. This example-based growth claim is false on its
stated leading exponent scale. Let A_n denote the number of permutations
on n labels whose set of cycle sizes is [m] for some m. For K the largest
integer with t_K=K(K+1)/2<=n, the correct logarithmic result is

               log(A_n/n!)=-log(K!)+O(K/log K),
               log(A_n/n!) ~ -sqrt(n/2) log n.

This is a log-asymptotic, not a relative-error asymptotic for A_n.
The distinct-length expectation proof in PROOFS.md passed audit: all
coefficients are positive, the reference mass is attained by taking
the K required cycles and at most one repeat, and the estimates used
for m small and near K are uniform in their respective regimes.

Proof of the count statement: retain the exact positive term W_m(1) and
use the pre-normalization Cauchy bound for any x>1,

 W_m(1) <= exp(sum_{j<=m} x^j/j) x^(-(n-t_m))/m!.

Choose x=K^(1/m), d=K-m, and let S_m=sum_{j<=m} x^j/j as in the
expectation proof. Then K! W_m(1)<=exp(S_m) K^(d-(n-t_m)/m)
and (n-t_m)/m-d>=d(d+1)/(2m). For m>=K/2, S_m=O(K/log K) and the
power of K is at most one. For m<K/2, S_m=O(K) and the power has
logarithm <= -(K/4)log K, so even all these terms combined are
negligible. Summing at most K terms gives
A_n/n! <= (1/K!) exp(O(K/log K)), while W_K(1)>=1/(2K K!).
This proves the formula. Stirling and K=sqrt(2n)+O(1) give the second.
The original expectation asymptotic is true and is not contradicted.
