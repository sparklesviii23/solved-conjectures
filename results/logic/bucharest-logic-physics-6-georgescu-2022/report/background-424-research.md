**Earlier working note. The current report supersedes this material.**

# 424 — A radical lifting criterion and a finite noncommutative obstruction


Open problem (3) asks which algebras in a semidegenerate congruence-modular variety satisfy Proposition 4.4, and whether the class exceeds the semiprime algebras. The proposition concerns the **canonical** map. The archive settled strict enlargement in commutative rings. Here is a criterion valid throughout the stated varieties, and an example where even abstract isomorphism fails.

Put $r=\rho_A(\Delta)$, the intersection of prime congruences. The criterion uses just the congruence lattice and $r$:

> Whenever $\alpha,\beta\ge r$ have $\alpha\vee\beta=\nabla$ and $\alpha\cap\beta=r$, there are complementary congruences $\gamma,\delta$ of $A$ with $\gamma\le\alpha$ and $\delta\le\beta$.

Equivalently, every complementary splitting of the interval $[r,\nabla]$ lifts to one of the whole lattice. This involves no reticulation computations. For finite congruence lattices it is a finite decision test.

**Proof.** Write $q(\theta)=(\theta\vee r)/r$. Under the quotient correspondence the commutator of $q(\theta),q(\eta)$ equals $q([\theta,\eta])$ by the quotient law and join distributivity, since terms involving $r$ lie below $r$. Thus prime congruences of $A/r$ correspond exactly to primes of $A$, all of which contain $r$. In particular $A/r$ is semiprime. The map $q$ takes compact congruences onto compact congruences by lifting finite generating pairs, hence takes the source's finite-join and commutator closure $C(A)$ onto $C(A/r)$. The prime-containment test of Lemma 3.2(6) now identifies $L(A)$ isomorphically with $L(A/r)$ by $\lambda_A(\theta)\mapsto\lambda_{A/r}(q(\theta))$.

If $\gamma,\delta$ are complements, their join maps to the top and their commutator maps to zero. By Lemma 4.1 they map to complements. Proposition 4.4 applied to $A/r$ therefore identifies the canonical Boolean map for $A$ with
\[
 B(\operatorname{Con} A)\longrightarrow B([r,\nabla]),\qquad \gamma\longmapsto\gamma\vee r .
\]
This is injective by Lemma 4.3. Surjectivity implies the displayed criterion by taking a preimage and its complement. Conversely such $\gamma,\delta$ have images below the indicated complementary pair. In the Boolean center, taking complements reverses the second inequality and forces equality in the first. This proves necessity and sufficiency. If only abstract isomorphism is intended, the corresponding centers to compare are precisely $B(\operatorname{Con}A)$ and $B([r,\nabla])$. For finite centers the criterion is equivalent also to abstract isomorphism by injectivity.

**Obstruction.** Use the semidegenerate congruence-permutable variety of unital associative rings, in which congruences are two-sided ideals and $[I,J]=IJ+JI$. Put $A=UT_2(\mathbb F_2)$. The strictly upper triangular ideal $N$ squares to zero, hence lies in every prime. The two diagonal projections to $\mathbb F_2$ have prime kernels with intersection $N$, so $r=N$. The quotient is $\mathbb F_2\times\mathbb F_2$ with four complemented ideals. In $A$ a complementary pair of ideals gives central idempotents by writing $1=e+f$ in the two summands, whose cross products vanish. Conversely central idempotents give complementary ideals. Commuting with the matrix units $e_{11}$ and $e_{12}$ forces a matrix to be scalar, so there are only two complemented ideals. Thus the two Boolean algebras have cardinalities two and four. This finite example even satisfies compactness closure under commutators.

**Strict inclusion.** In the same variety $\mathbb Z/4$ has a nonzero radical $(2)$ and both Boolean centers have two elements, so the criterion holds. Strictness therefore occurs in a variety where the criterion can also fail. It need not occur in every variety, for example when every algebra is already semiprime.

Source: [LOGIC_PHYSICS-6](https://arxiv.org/abs/2207.06962). The prior comparison uses the archived write-up and the ledger.
