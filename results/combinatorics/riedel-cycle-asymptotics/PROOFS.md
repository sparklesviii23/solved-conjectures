# Three asymptotics for random cycle structures

Private proof note, 29 November 2026. The three expectation conjectures are due
to Marko Riedel. These arguments address the expectation questions, not every
auxiliary conjecture in the source notes.

## 1. Nested cycle partitions (A392471)

Let X_n count components in a uniformly random nested cycle partition on n
labels. Then E X_n ~ exp(-gamma/2) sqrt(n), where gamma is the
Euler–Mascheroni constant. Also X_n/sqrt(n) tends to exp(-gamma/2) in
probability with exponentially small fixed-relative-deviation tails at
speed sqrt(n).

A component is a set of directed cycles of distinct lengths, with nesting
determined by decreasing length. The marked exponential generating function
is exp(u Q(z)), with Q(z)=prod_{m>=1}(1+z^m/m)-1. Set A=exp(-gamma).
We first show [z^j]Q(z) -> A. In the norm of absolute coefficient sums,

  H(z) = (1+z) exp(-z) exp(sum_{m>=2} (log(1+z^m/m)-z^m/m))

is well defined with summable coefficients: each logarithmic correction has
norm at most sum_{l>=2} 1/(l m^l), and their sum over m converges.
The product defining Q+1 is H(z)/(1-z), since sum z^m/m=-log(1-z).
For j>0, [z^j]Q is the j-th partial sum of the coefficients of H.
Its limit is H(1), which is the limit of
prod_{m=1}^N ((1+1/m) exp(-1/m)) = (N+1) exp(-sum_{m=1}^N 1/m).
This tends to A. This first coefficient limit is classical; see Proposition 1
of the Flajolet et al. paper listed below.

For each fixed u>0 let Z_n(u)=[z^n]exp(u Q(z)). We claim
log Z_n(u)/sqrt(n) -> 2 sqrt(u A). For the upper bound take
r=1-sqrt(uA/n). Positivity gives Z_n(u)<=r^(-n)exp(u Q(r)); by H(r)->A
the logarithm of the right side is 2 sqrt(uAn)+o(sqrt(n)).
For the lower bound choose 0<epsilon<A and m0 fixed with [z^j]Q>=A-epsilon
for every j>=m0. Then for any positive integer k with km0<=n,

  Z_n(u) >= (u(A-epsilon))^k/k! * binom(n-km0+k-1,k-1).

This counts compositions with all k parts at least m0. Put
k=floor(sqrt(u(A-epsilon)n)). The binomial numerator is a product of k-1
terms n+O(k); its log equals (k-1)log n+O(k^2/n). Dividing by (k-1)! and
using Stirling gives the claimed liminf with A-epsilon. Let epsilon tend
to zero.

Now the convex log moment generating function of X_n, divided by sqrt(n),
is [log Z_n(exp(t))-log Z_n(1)]/sqrt(n). It converges pointwise to
2 sqrt(A)(exp(t/2)-1). Its derivative at zero equals E X_n/sqrt(n);
the lower and upper secant slopes at -h,0,h bound that derivative for
every h>0. Take n->infinity then h->0 to get sqrt(A).
For any fixed deviation epsilon>0, small positive or negative t in the
exponential Markov bound gives an exponent bounded above by a negative
constant times sqrt(n), proving concentration.

## 2–3. Restricted permutations (A393036 and A392215)

Choose uniformly from permutations of n labels whose set of cycle lengths
is an initial interval [m]={1,...,m}. Write M for the number of distinct
lengths, C for the total number of cycles, and K for the largest integer
with K(K+1)/2<=n. Then

  E M = K + O(K/log K),  E C = K + O(K/log K).

In particular both conjectured expectation coefficients equal sqrt(2).
The same estimates below give convergence in probability for both ratios.

Write t_m=m(m+1)/2. Extracting one required cycle of each length in the
cycle-index weight gives the remaining generating function

  B_m(z,w)=prod_{j=1}^m sum_{l>=0} w^l z^(jl)/(j^l (l+1)!).

The normalized count (divide by n!) for M=m with w marking extra cycles
J=C-M is W_m(w)=(1/m!)[z^(n-t_m)] B_m(z,w). Indeed the factor
exp(w z^j/j)-1 becomes w z^j/j times the displayed sum. This algebra does
not designate a particular cycle in a permutation.

The total weight Z=sum_m W_m(1) is at least 1/(2K K!). For m=K, if
n=t_K choose no extra cycle. Otherwise r=n-t_K is in [1,K], and one extra
r-cycle gives exactly the weight 1/(K! 2r). Hereafter n is sufficiently large
that K>=3; the positive m are all the possibilities for n>0.

For m in [1,K], let d=K-m, r=n-t_m, x=K^(1/m), and
S_m=sum_{j=1}^m x^j/j. Since 1/(l+1)!<=1/l!, positivity gives

  W_m(w)/Z <= 2K exp(w S_m) K^(d-r/m)    (w>=0),

using K!/m! <= K^d. The decisive term is
r/m-d >= d(d+1)/(2m), from r>=t_K-t_m=d(K+m+1)/2.
To bound S_m, split at m/2. The first half contributes at most
sqrt(K)(1+log K). The other contributes at most
(2K/m)/(1-exp(-log K/m)) <= 2K/m+2K/log K.
The last inequality follows from 1/(1-exp(-u))=1+1/(exp(u)-1)<=1+1/u.
Thus S_m=O(K/log K) for m>=K/2, uniformly, and S_m=O(K) for every m.

For m<K/2, d(d+1)/(2m)>=K/4. With w=1 the contribution to probability
summed over all these m is exp(-Omega(K log K)). For m>=K/2 and
d>=A_0 K/log K, we have
(d(d+1)/(2m)) log K >= A_0^2 K/(2 log K). Taking the constant A_0
large enough, the total probability in this deviation range is
exp(-Omega(K/log K)), absorbing at most K prefactors 2K.
Since 0<=K-M<=K, this proves E(K-M)=O(K/log K).

For J=C-M, with w=2 the same bound after dropping K^(d-r/m)<=1 gives
E[2^J 1_{M>=K/2}] <= 2K^2 exp(O(K/log K)).
By Markov, for large enough fixed A_1 the probability of J>=A_1 K/log K
and M>=K/2 is exp(-Omega(K/log K)). The omitted event M<K/2 was already
bounded. Since J<=n=O(K^2), E J=O(K/log K). Combine with
C=M+J and K=sqrt(2n)+O(1) for the two expectation asymptotics.

## Sources and overlap check

- https://combinatorialsums.risc.jku.at/papers/ncp-comp2.pdf (nested expectation conjecture)
- https://oeis.org/A392471 and https://oeis.org/A308338 (nested enumeration)
- https://arxiv.org/abs/math/0606370 (classical distinct-cycle coefficient limit)
- https://combinatorialsums.risc.jku.at/papers/dcs-statA.pdf (distinct lengths conjecture)
- https://combinatorialsums.risc.jku.at/papers/dcs-statB.pdf (total cycles conjecture)
- https://oeis.org/A393036 and https://oeis.org/A392215 (restricted enumeration)

Searched indexed X, arXiv, MathOverflow/Math Stack Exchange, OEIS, and
GitHub with the three sequence IDs, titles, author's name, and proof,
asymptotic, and constant terms on 29 November 2026. No matching proof of
these expectation asymptotics surfaced. Search coverage is not proof of
priority. The nearby 3-tori conjecture A393519 is already marked resolved
in its OEIS source and is not included. The note on restricted permutations
also discusses a separate count asymptotic; it is not resolved here.
