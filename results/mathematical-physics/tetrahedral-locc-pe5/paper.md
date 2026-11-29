# Two classical messages attain the separable optimum for tetrahedral two-qubit states

## Abstract

We answer [Open Quantum Problems proposal PE5](https://openquantumproblems.com/np/PE5) affirmatively. For four equiprobable rotated singlets with regular tetrahedral rotation axes, a protocol with two classical messages achieves the separable optimum $(1+1/\sqrt{2})/4$ at $\theta=\pi/8$. The protocol uses a weak measurement on Bob's qubit, a conditional trine on Alice's, and a final two-outcome measurement on Bob's. The same construction attains $(1+\sin(2\theta))/4$ for every $0\leq\theta\leq\pi/4$. We give a self-contained separable upper bound.

## 1. Statement

Let $t_0,\ldots,t_3$ be unit vectors at the vertices of a regular tetrahedron, so that $\sum_i t_i=0$ and $t_i\cdot t_j=-1/3$ for $i\ne j$. Alice and Bob receive one of four equiprobable states $|\psi_i\rangle=(I\otimes U_i)|S\rangle$, where
$|S\rangle=(|01\rangle-|10\rangle)/\sqrt{2}$ and
$U_i=\cos(\theta)I-i\sin(\theta)t_i\cdot\sigma$.
Here $\sigma$ denotes the three Pauli matrices. We use the convention in which $U_i$ rotates Bloch vectors by $+2\theta$ about $t_i$; write $R_i$ for this rotation. Set $P(v)=(I+v\cdot\sigma)/2$ for any Bloch vector $v$ of norm at most one.

**Theorem.** For $0\leq\theta\leq\pi/4$, the optimal success probability over finite-round local operations and classical communication, without extra shared entanglement, equals the separable optimum $(1+\sin(2\theta))/4$. A protocol with three local measurement stages and two messages attains it.

## 2. A protocol achieving the bound

Let $d=2\sqrt{2}/3$ and $x_{ij}=(t_j\times t_i)/d$ for $i\neq j$. For every fixed $i$, the three $x_{ij}$ are unit vectors whose sum is zero. For an ordered pair $(i,j)$, define
$$
y_i=-t_i\times x_{ij}=-\frac{t_j+t_i/3}{d},\qquad
y_j=-t_j\times x_{ij}=\frac{t_i+t_j/3}{d}.
$$
These are unit vectors and satisfy the identity
$$
\frac14 y_i+\frac34 y_j=\frac{t_i}{\sqrt2}.
$$

1. Bob applies the instrument with positive Kraus matrices $\sqrt{B_i}$, where $B_i=P(t_i/\sqrt{2})/2$, and sends $i$ to Alice. The four effects sum to the identity, and all are positive definite.
2. Alice measures the conditional trine with effects $A_{j|i}=2P(x_{ij})/3$ for $j\ne i$, and sends the outcome $j$ to Bob.
3. Bob measures the two effects $B_i^{-1/2}F_kB_i^{-1/2}$, where $F_i=P(y_i)/8$ and $F_j=3P(y_j)/8$. These are positive and sum to the identity because the average identity above gives $F_i+F_j=B_i$. Bob guesses his final outcome $k\in\{i,j\}$.

The resulting effective product leaf is $A_{j|i}\otimes F_k$. On a leaf guessed as $k$, the vectors obey $x_{ij}\perp t_k$ and $y_k=-t_k\times x_{ij}$. Thus the normalized product overlap of this leaf with its assigned rotated singlet is
$$
\operatorname{Tr}\!\left[(P(x_{ij})\otimes P(y_k))|\psi_k\rangle\langle\psi_k|\right]
=\frac{1-y_k\cdot R_kx_{ij}}4
=\frac{1+\sin(2\theta)}4.
$$
The leaf traces sum to four by POVM completeness. Averaging with the priors $1/4$ proves the claimed success probability.

## 3. Separable upper bound

Put $c=\cos(2\theta)$, $s=\sin(2\theta)$, and use the Hermitian test operator
$$
Y=\frac{1+s-c}{4}I+c|S\rangle\langle S|.
$$
For unit Bloch vectors $x,y$, the expectation of $Y-|\psi_k\rangle\langle\psi_k|$ on the product $P(x)\otimes P(y)$ is $[s+y\cdot(R_k-cI)x]/4$. The transverse block of $R_k-cI$ is $s$ times a right-angle rotation; the longitudinal eigenvalue is $1-c\le s$ for $0\leq\theta\leq\pi/4$. Therefore the operator norm of $R_k-cI$ is $s$. The displayed expectation is nonnegative on pure products and hence on every separable effect. For any separable POVM with effects $M_k$ and guesses $k$, summing gives
$$
\frac14\sum_k\operatorname{Tr}(M_k|\psi_k\rangle\langle\psi_k|)
\leq \frac14\operatorname{Tr}Y
=\frac{1+s}{4}.
$$
Finite-round local protocols are separable. The exhibited protocol equals this upper bound, so the supremum is a maximum.

## Reference and reproducibility

The [baseline manuscript](https://openquantumproblems.com/research/local-discrimination-entangled-qubits.pdf), *Local discrimination of maximally entangled two-qubit states: the separable optimum and when one message attains it*, 18 November 2026, gives the separable and one-way optima and explicitly leaves the two-way gap open in Section 2. A targeted search did not locate the present two-message protocol; priority has not been independently established.

The exact matrix replay checks the 24 leaves and Born-rule score. The [Lean source](lean/TetrahedralLOCC.lean) covers the finite Bloch-vector identities, not the full quantum theorem; see [audit notes](AUDIT.md).
