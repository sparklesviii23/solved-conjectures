# Erdős 261(ii) — arithmetic of finite endings

**Partial results. No universal proof or counterexample.** The target is to express $n/2^n$ as a sum of at least two distinct positive-index terms $a/2^a$ for every $n\ge1$. This work does not claim publication priority.

## Where to start

* [The exact termination rule](proof.md) explains the open all-start question.
* [The finite verification through ten billion](ten_billion.md) gives the checkpoint calculations and replay commands.
* [The carry obstruction](carries.md) and [the lower bound on carries](carry_size.md) explain why simultaneous vanishing of the raw pieces cannot work at a deep cut.
* [The signed-digit approach](signed.md) records the unfinished work on allowing two copies of each index. The five draft arguments linked there are unverified.
* [Python check output](python-checks.txt) records the finite consistency tests. [Exploratory files](exploratory/README.md) preserve earlier searches and an incomplete draft.

## Main result on endpoints

[The number of possible terminal residues](endpoint_order.md) satisfies
$$
 \#\{D(q)/q\bmod 2^t : q\text{ odd}\}\asymp 2^t/t.
$$
Here $D(q)=\sum_j j2^j e_j(q)$ for the binary digits $e_j$. Every one of these classes occurs at unbounded spans with varying starts. The number of possible final levels in any interval of $X$ consecutive integers is $O(X/\log(2X))$. The lower bound is for residue classes and gives no lower bound for visits by a specified start.

The upper bound uses [a local Fourier cost lemma](local_cost.md), [a bound on large Fourier sums](large_values.md) and [the residue moments](collision_moments.md). The lower bound uses [the second moment of endpoint roots](endpoint_moment.md) and [Fourier decorrelation under multiplication](dilation.md). These are research proofs with finite consistency tests and have not been independently reviewed or formally verified.

## Long spans and carries

[Successive carries near powers of two](multicarries.md) gives an exact test through spans of order $(\log n)^2/\log\log n$ in specified windows. [Rational windows](rational_windows.md) treats endpoints close to $2^m/u$ for odd $u$. Under its explicit size condition, each fixed $m,u$ and block of $m$ spans admits at most one start and endpoint. The signed calculation includes the borrows before separating the coefficients.

[The carry obstruction](carries.md) proves that the two raw terms in the proposed split cannot vanish together at a cut $p>m$. Writing $E=2^m A+T$, the coefficient $A$ is odd for every candidate. Exactness then forces $T$ to be an odd multiple of $2^m$. [Carry size](carry_size.md) classifies every solution with zero raw carry at the original positive-width cut, including the borrowed version. It gives quantitative lower bounds on the necessary carry. [A span bound](long_blocks.md) restricts the sparsity of either binary digit on long exact words.

[All fixed congruences](local_exact.md) permits a prescribed class of starts modulo any positive integer together with any prescribed terminal selection word and leading binary interval. This works also for odd starts. In particular at precision $2^h$ every triple $(n,H,q)$ with odd $q$ and $Hq\equiv D(q)\pmod{2^h}$ occurs modulo $2^h$ in genuine exact solutions of arbitrarily large span. Their starting integers are allowed to grow.

[Exact solutions with prescribed data](prescribed.md) gives infinitely many solutions in every arithmetic progression of starts and every leading binary interval simultaneously. For even starts one can instead prescribe leading digits, trailing digits, the length modulo a fixed integer and an arbitrary terminal selection pattern containing the last index. This proves sharpness of the terminal low-bit condition when the start varies. [Paired solutions](paired.md) obtains these results at spans asymptotic to twice the binary length, with two different starts sharing one endpoint.

[The elementary image estimate](image.md) gives a uniform loss of possible states at every offset. [The fiber theorem](fibers.md) shows that the number of $t$-bit words producing a specified carry residue is at most $2^{o(t)}$, uniformly in both the residue and the offset. Thus $2^{t-o(t)}$ endpoint classes survive at depth $t$, even though their proportion tends to zero.

[The earlier quantitative estimate](endpoint_rate.md) bounds the number of possible final levels in any interval of length $X$, allowing all starts, by $O_\eta(X/(\log_2 X)^{\gamma-\eta})$ for $\gamma=\tfrac12\log_2(4/3)$ and any $\eta>0$. This proof uses [the second and third moments](collision_moments.md) and [the Fourier cube estimate](uniformity.md). These are research arguments with finite consistency tests. The main proof does not rely on any experiment or hypothesis about random digits. Section 4 reduces the all-start assertion to a decidable set with $O(X/\log X)$ representatives through $X$.

[Independent corrections](trades.md) gives exact finite sums for **every** prescribed start if each index may occur up to three times. It uses $\lfloor\log_2 n\rfloor+11$ positions or fewer and a 24-row certificate. This relaxed result leaves the distinctness requirement unresolved.

## Finite coverage

[Two representations through ten billion](ten_billion.md) gives a finite, computer-assisted proof that every $1\le n\le10{,}000{,}000{,}000$ has at least two distinct representations with common largest exponent $353{,}617{,}531{,}486$. It also treats all dyadic targets at this denominator level. [The earlier synchronization test](synchronization.md) starts from every strict integer distance through $2^{31}$ and reaches a different endpoint.

The universal question remains open in this work. The exact constructions leave the middle digits and the size of the start free. The computations verify specific finite ranges. A general proof still needs to produce an exact word for the specified integer, or show that a particular integer has none.

## Earlier exact constructions

[Simultaneous divisibility and size](modulus.md) classifies all short solutions for starts in explicit windows around powers of two. It gives two infinite families besides the all-ones case. The span restriction remains essential to the argument.

[Exact starts and prescribed starts](exact.md) gives exact solutions for infinitely many starts with any specified binary prefix and any suffix ending in 10. For each fixed start it also constructs nonzero errors of either sign divisible by any fixed modulus with arbitrarily small normalized size. The missing step is forcing zero for the prescribed start.

## Testing the proposed Langlands connection

[Nonlinear Frobenius models](nonlinear.md) extends the trace obstruction to algebraic root choices with locally analytic coefficients and polynomial prime indices. Section 4 tests a growing family of cyclotomic residue filters, proves that odd-prime squares plus one are impossible endpoints, and identifies the unsatisfied starting-value constraint. This is a research draft, not a proof of universal termination.

[The trace obstruction](langlands.md) gives a proof that no fixed finite rational linear combination of continuous 2-adic Galois traces over the rationals, unramified outside finitely many primes, agrees with the strict remainders at every sufficiently large prime. It uses finite Chebotarev and a rigidity argument for 2-adic digit sums. This excludes a direct encoding only. The proof is a research draft and has not been formally verified.

## Recurrence and infinite orbits

[Separation from rationals](separation.md) uses additive relations and Fourier estimates to show that matching or complementary blocks a distance $p$ apart, starting at index $k+1$, have length $L\le C p^{2/3}+2\log_2(k+p+L+2)$. [A refinement](square_root.md) replaces the power by $1/2+\epsilon$ for any fixed $\epsilon>0$, using Bourgain's theorem on complete subgroup sums. This gives a restriction even on long spans. A gap in these repetitions does not force any required terminal pattern.

For each $n\ge2$ there is an explicit, infinite, positive-remainder orbit. It obeys the integer tail identity and the lower bound of half a bit of empirical entropy per digit. At an equality $2R_{j-1}=j$ it skips $j$ and continues, whereas a finite solution can take $j$ and stop. Thus positivity, integrality, and high entropy are compatible. To prove termination one has to force the correct equality or another allowed path to it.

[The arithmetic test](target.md) derives two exact criteria. For a strict expansion with binary tail $x_k$ and scaled remainder $r_k$, let $h_k=|2r_k-(k+2)|$, $y_k=|x_k-1/2|$ and $F(0.b_1b_2\ldots)=\sum i b_i2^{-i}$. Then
$$
 k y_k+F(y_k)=(h_k+1)/2.
$$
For odd $k$ this lies on the integer lattice. The universal claim is equivalent to finding for every $n\ge2$ an admissible expansion with left-hand lower limit $\liminf k(1/2-x_k)<2$ along odd $k$ with $x_k<1/2$. The only possible value below 2 is 1. Section 4 gives a finite version using a zero followed by a run of ones. **Forcing the required visit for every start remains open in this work.**

## Proofs and dependencies

* [The exact two-state rule](proof.md) treats the earliest possible finite ending. [The contact count](contacts.md) handles all possible endings, including alternatives after a split.
* [The arithmetic test](target.md) uses the positive continuation from the contact count. [The sparse descent](termination.md) reduces the starts needing verification to a set of natural density zero.
* [Arithmetic restrictions on levels](endpoints.md), [factor complexity](complexity.md), and [empirical entropy](empirical.md) describe necessary conditions. [Local distribution](local.md) explains the limitations of checking finite digit and residue patterns across different starts.
* [The lattice-point estimate](hyperbola.md) and [the quadratic exponential sum estimate](quadratic.md) bound the number of early contacts. The latter gives an upper bound $(1/3.03+o(1))X/\log_2 X$ on the number of contacts through $X$. This leaves zero contacts possible.

## Reproduction

From this directory, the following quick checks use only Python 3 and the stored tables. Keep assertions enabled.

```sh
python3 check.py
python3 check_carries.py
python3 check_trades.py
python3 check_multicarries.py
python3 check_rational_windows.py
python3 check_carry_size.py
python3 check_long_blocks.py
python3 check_prescribed.py
python3 check_local_exact.py
python3 check_image.py
python3 check_fibers.py
python3 check_roots.py
python3 check_spectrum.py
python3 check_exact.py
python3 check_modulus.py
python3 check_contacts.py
python3 check_pattern.py
python3 check_target.py
python3 check_empirical.py
python3 check_separation.py
python3 check_local.py
python3 check_langlands.py
python3 check_nonlinear.py
```

The finite checks exercise identities and counting estimates. They do not prove any asymptotic or all-start assertion. The C++17 commands for the earlier exhaustive finite runs are in [proof.md](proof.md) and [termination.md](termination.md). Those runs checked all starts through 16,777,215 using the descent method. They are separate from the quick checks.

### Lean proofs

[Carry261.lean](Carry261.lean) checks the general long-cut identity and parity obstruction for binary words. [Sync261.lean](Sync261.lean) proves that a successful folded test yields genuine finite sums, proves that unbounded certificates would suffice, and checks the concrete range $1\le n\le20$ at endpoint 392 by kernel reduction. The unbounded-certificate hypothesis is not proved. The large C++ runs are separate from the formal proof.

Use the included `lean-toolchain` and `lakefile.toml` with a Lean installation and mathlib. From this directory a fresh checkout can use

```sh
lake update
lake exe cache get
lake env lean Carry261.lean
lake env lean Sync261.lean
```

The two files were checked using the pinned Lean and mathlib versions in a local environment. The declarations inspected by `#print axioms` use only `propext`, `Classical.choice` and `Quot.sound`.

## References and scope

The [problem statement](https://www.erdosproblems.com/261) includes the known infinite family of Borwein and Loring. [Tengely, Ulas and Zygadło](https://arxiv.org/abs/2008.01501) study finite representations. The [working report](https://www.erdosproblemaday.com/report/261) describes a greedy approach.

The suggested [Langlands reciprocity document](https://www.alphaxiv.org/abs/2612.anonymous-solutions-to-langlands-reciprocity.pdf) indexes formal declarations. No theorem from that document is used here. No reduction of this growing-modulus recurrence to an automorphic or Galois representation with the needed hitting property was established.
