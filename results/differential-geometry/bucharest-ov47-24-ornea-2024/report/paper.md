# Algebraic dimension of a cone quotient

**Pomirleanu Vlad-Andrei**

Bucharest report 439 · 25 December 2026 · Proposed proof

**Abstract.** Meromorphic functions on a cone quotient lift to functions that are unchanged by the contraction. Extending them and examining the algebraic closure of the action turns the original dimension question into a count of independent rational invariants.

## Question and argument

**Claim.** For the open algebraic cone presentation $M=X^\circ/\langle A\rangle$ in [Question 47.24](https://arxiv.org/abs/2208.07188), with $X^\circ=X\setminus\{o\}$ and $\dim X=n\ge2$, one has $a(M)=n-d$ where $d$ is the dimension of a general $G=\overline{\langle A\rangle}^{\,\mathrm{Zar}}$ orbit on $X^\circ$. This includes the non-diagonal case. The argument uses the contracting algebraic structure of the question (see also [Ornea–Verbitsky, Theorems 6.16 and 7.10](https://arxiv.org/abs/2606.06072)). Normalize at the vertex if necessary. Normalization is equivariant, leaves the smooth punctured cone unchanged, and the attractive vertex is unique in this connected cone presentation.

**From meromorphic to rational.** Lift a meromorphic function to $f$ on $X^\circ$. It extends meromorphically to the normal cone by the Hartogs extension theorem for meromorphic functions: the closure of its graph across $\{o\}\times\mathbb P^1$ is analytic by Remmert–Stein since $n>1$, and proper and generically one-to-one over $X$. Write $f=u/v$ in the analytic local fraction field at $o$. For every $m$ the equality
\[
 (g^*u)v-u(g^*v)=0 \pmod{\mathfrak m_o^m}
\]
is Zariski closed in $g\in G$, since the algebraic and analytic finite jets agree and the vertex is fixed. It holds for all powers of $A$, hence for $G$. Krull intersection and analytic continuation give $G$-invariance everywhere.

Choose a positive grading subgroup $\mathbb C^*\subset G$. In a linear contracting realization, the vector of minus log-absolute-values of the eigenvalues satisfies the character relations of the torus of the semisimple part. A positive rational approximation within those rational linear equations, scaled to integral weights, gives the subgroup. Its action yields positive weighted coordinates generating the affine cone ring. Analytic germs admit convergent expansions into weighted homogeneous polynomial restrictions, by expanding in these coordinates. If $f\ne0$, let $u_i,v_j$ be the first nonzero homogeneous components in the ring. In $u(t x)v(x)=u(x)v(t x)$, comparison of the lowest powers of $t$ gives $i=j$ and $u_i v=u v_i$. Thus $f=u_i/v_i$ is rational. The argument does not require the entire orbit space to be quasi-projective.

**Dimension.** Conversely every invariant rational function descends meromorphically by local sections of the covering. Hence $\mathcal M(M)=\mathbb C(X)^G$. Rosenlicht's rational quotient theorem in characteristic zero identifies its transcendence degree with $n-d$ by the general fiber dimension formula. Finite components of $G$ cannot change it. If one allows dimension one outside the book's LCK convention, a punctured line quotient is elliptic and the formula fails there, exactly where the graph-extension dimension inequality fails.

## Sources and evidence

[Original question](https://arxiv.org/abs/2208.07188) · [Problem statement](../problem.md) · [Earlier material](../README.md)
