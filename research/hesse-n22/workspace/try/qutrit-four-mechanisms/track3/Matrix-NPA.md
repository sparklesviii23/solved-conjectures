# Track 3. Dimension-three matrix moments

**Gate 0 certifies no positive universal visibility.** The SDP with one freely chosen basis and constraints saying that every labeling of that basis fails is feasible at every positive visibility. Exact physical Hesse evaluations witness the obstruction. It survives every valid dimension-three identity and every truncation level that retains this basis quantifier.

## Gate 0

For a Parseval contact tuple \(X=(c_i,P_i,A_i)_i\), put \(s_i=\operatorname{tr}A_i\) and \(\alpha=(1-v)/3\). The score for basis \(Q\) and assignment \(a\) is

\[
F_v(X,Q,a)=\sum_{r=0}^2
\bigl(\alpha s_{a_r}-\operatorname{tr}(A_{a_r}Q_r)\bigr).
\]

A separating contact must satisfy \(F_v(X,Q,a)<0\) **for every** orthonormal basis \(Q\) and every assignment \(a\). Appending \(Q\) as operator variables and imposing \(F_v(X,Q,a)\le0\) for every \(a\) encodes failure of a **chosen** basis. A single contact tuple can have both a failing and a passing basis. Symmetrizing slot and contact labels preserves the feasibility of its failing basis.

Take the nine Hesse rays formed by shifting \((0,1,-\omega^t)/\sqrt2\), with \(t=0,1,2\), \(\omega^3=1\), \(\omega\ne1\). Let \(E_g\) project onto the missing coordinate \(g\). Put \(c_i=1/3\) and \(A_i=E_g\). The three projectors in group \(g\) sum to \(I-E_g\). Thus \(\sum_i c_iP_i=I\), every \(A_iP_i=0\), and all \(s_i=1\). The contact projectors are linearly independent because their nine-by-nine Hilbert–Schmidt Gram matrix is \((3/4)I+(1/4)J\).

The Fourier basis satisfies \(\operatorname{tr}(A_iQ_r)=1/3\) for every \(i,r\), giving score \(-v\) for every assignment. In the coordinate basis, label slot \(r\) with a contact whose cost is supported at \((r+1)\bmod3\). This gives score \(1-v\). For \(0<v<1\) the very same tuple has both strict failure and a passing basis. The closed chosen-basis test is also feasible at \(v=0\). These physical points are feasible in all the cones below, so there is no positive lower certificate from their infeasibility.

## Exact SDP construction

Use the algebra of tracial polynomials in Hermitian letters \(P_i,A_i,Q_r\). Each letter has degree one. Scalar traces commute. The matrix trace is unnormalized, so \(\operatorname{tr}(I)=3\). A scalar moment functional \(L\) maps polynomials of total degree at most four to complex numbers, with \(L(1)=1\), conjugate moments identified, and invariance under simultaneous contact permutations and independent basis-slot permutations.

- The main Hermitian Gram cone has entries \(L(\operatorname{tr}(u^*w))\) for reduced matrix words \(u,w\) of length at most two. Quotient by \(P_i^2=P_i\), \(Q_rQ_s=\delta_{rs}Q_r\), and \(A_iP_i=P_iA_i=0\).
- A scalar Gram cone has entries \(L(\bar f g)\) for scalar trace monomials of total degree at most two. Both cones use the same moment for coincident trace polynomials, including products arising from the rank-one rule \(\operatorname{tr}(RXRY)=\operatorname{tr}(RX)\operatorname{tr}(RY)\) for \(R=P_i,Q_r\). Single projections have trace one.
- For each cost use the PSD localizer with entries \(L(\operatorname{tr}(u^*A_iw))\) for words of degree at most one. Affine rows impose traced Parseval and slot completeness against words and trace factors to degree four. Scalar multiples of \(\sum_i\operatorname{tr}A_i=9\) also go to degree four.
- Impose the fourth fundamental trace identity for every ordered tuple of four letters. Add \(-L(F_v(X,Q,a))\ge0\) for the five possible equality patterns of assigned labels in the ordered slots.
- The five-ray affine cut below uses the same degree-four variables. There are two placements according to whether the pivot is in the five-element subset.

Physical evaluations give positive sesquilinear forms on matrix and scalar evaluations. Affine relations and trace identities hold pointwise. Averaging an evaluation over the finite relabeling group preserves these properties. The Fourier evaluation in Gate 0 therefore certifies feasibility including the five-ray cut. No numerical conic classification is needed.

### Symmetry reduction

At \(n=9\) there are 427 reduced words, from \(1+21+21^2\) after idempotency, slot exclusion and contact reductions. Write \(V_n\) for the permutation representation on \(n\) labels. The \(S_9\times S_3\) character of the word space is

\[
1 - V_9 + V_3 + 4V_9^{\otimes 2} + 4(V_9\boxtimes V_3).
\]

The term for words of length two comes from \((2V_9+V_3)^{\otimes 2}\) with \(3V_9+V_3^{\otimes 2}\) removed. \(V_9^{\otimes 2}\) splits into twice the trivial, three times \([8,1]\), and once each \([7,2]\), \([7,1,1]\). An invariant operator is PSD exactly when its multiplicity blocks are PSD.

| Contact irrep | Slot irrep | Word block | Scalar trace block |
|---|---|---:|---:|
| \([9]\) | \([3]\) | 13 | 10 |
| \([8,1]\) | \([3]\) | 15 | 10 |
| \([7,2]\) | \([3]\) | 4 | 4 |
| \([7,1,1]\) | \([3]\) | 4 | 1 |
| \([9]\) | \([2,1]\) | 5 | 2 |
| \([8,1]\) | \([2,1]\) | 4 | 2 |

The scalar cone has 262 monomials. Its representation is the sum of the constant, \(V_9\) for the cost traces, unordered distinct pairs for \(PP\), two copies of \(\operatorname{Sym}^2 V_9\) for \(AA\) and products of cost traces, ordered distinct pairs for \(PA\), and two copies of \(V_9\boxtimes V_3\) for \(PQ,AQ\). One representative cost localizer suffices. Its stabilizer \(S_8\times S_3\) gives blocks of sizes 6, 2 and 1 from \(3\mathbf1+2V_8+V_3\).

The companion [coefficient generator](trace_sdp.py) constructs the invariant moment keys, compressed affine PSD blocks and affine rows over the rationals. For two distinct labels, the symmetric rectangle with zero row sums gives the common \([7,2]\) line, and the antisymmetric triangular cycle gives the common \([7,1,1]\) line. The verifier rebuilds every coefficient block and checks its Hermitian adjoint symmetry. Prescribed unequal weights use weighted Parseval and cost normalization and have the subgroup preserving the weights. If weights are variables, moments must also track their commutative products with trace words. The equal-weight obstruction already applies.

### Cayley–Hamilton and the two Gram matrices

For \(B_1,\ldots,B_4\in M_3\), the degree-four fundamental trace identity is

\[
\sum_{\sigma\in S_4}\operatorname{sgn}(\sigma)
\prod_{c\ {\rm cycle\ of}\ \sigma}
\operatorname{tr}\left(\prod_{j\in c}B_j\right)=0.
\]

It is the vanishing of the fourth antisymmetrizer. It also follows by polarizing cubic Cayley–Hamilton and tracing against a fourth matrix. For four rank-one projectors the cycle traces give the permutation expansion of the four-vector Gram determinant \(\det(\langle\psi_i,\psi_j\rangle)_{i,j=1}^4\). The linear row in lifted variables contains products of separate traces. A single-trace word matrix lacks a coordinate for the disconnected term \(\operatorname{tr}(P_iP_j)\operatorname{tr}(P_kP_l)\). Multiplying the expectations would discard physical convex mixtures. The trace-monomial lift uses linear moment coordinates for the products.

The Hilbert–Schmidt overlap matrix \(X_{ij}=\operatorname{tr}(P_iP_j)\) is the Gram matrix of the projectors in a nine-dimensional real space. On any four Hesse labels its determinant is \(189/256\). The code checks this value and verifies the fourth identity on all \(9^4\) elementary-matrix tuples by multilinearity. The finite trace identities are necessary for a dimension-three evaluation. This truncation supplies no general representability theorem for pseudo-moments.

## Archival five-ray ghost

Fix an A-pivot in the archived ghost and let \(T\) be the five B-labels. Every BB overlap \(x_{jk}=\operatorname{tr}(P_jP_k)\) with \(j\ne k\) is \(5/8\). Every A-to-B normalized cost \(p_j=\operatorname{tr}(A_iP_j)/s_i\) is zero. Thus \(X_T=(3/8)I+(5/8)J\), with least eigenvalue \(3/8\).

For a rank-one normalized cost with eigenvector \(u\), compress the \(P_j\) to \(u^\perp\). The compressed Hermitian matrices span a real space of dimension at most four. A real unit vector in their coefficient kernel and Cauchy–Schwarz give

\[
\lambda_{\min}(X_T)\le
\sum_{j\in T}\|P_j-(I-uu^*)P_j(I-uu^*)\|_F^2
=\sum_{j\in T}(2p_j-p_j^2).
\]

Average over a spectral decomposition of the normalized positive cost and use concavity of \(2p-p^2\). In particular \(2\sum p_j\ge\lambda_{\min}(X_T)\). With \(D=\sum_{j\ne k\in T}(x_{jk}-5/8)^2\), the Frobenius bound gives \(\lambda_{\min}(X_T)\ge3/8-\sqrt D\). Using \(\sqrt D\le1/8+2D\), a degree-four row at a known trace cap \(s_i\le S\) is

\[
2\sum_{j\in T}\operatorname{tr}(A_iP_j)+2 S D - s_i/4\ge0.
\]

If \(s_i=0\) the row follows from \(D\ge0\). In the equal-weight model \(S=9\) suffices. The weighted ghost uses \(S=1/w_A\). Its normalized slack is exactly \(-1/4\). The stronger spectral bound already requires \(\sum p_j\ge3/16\), above the archive's binary ceiling \(937969/45211320\). The replay solves the seven-mass row system over the rationals and evaluates the cut. The rejection uses the additional cut. Bare CH rows involve cycle phases and disconnected trace products that the partial pair atoms leave unspecified. The older Flag-SOS Hesse polar pseudo-moment replaces polar variables while keeping physical geometry. The present gate contains no such polar variables, and its structural trace identities cannot detect that replacement.

## Benchmarks at \(v=3/4\)

Each tuple has a losing chosen basis and a passing labeled basis. In the table, the rank-one Hesse score is exact and the other passing scores are certified strict lower bounds.

| Benchmark | Losing basis | Passing score at \(3/4\) | Passing through |
|---|---|---:|---:|
| B1 isotropic Hesse | Coordinates | \(>21/500\) | \(t_3\) |
| B2 Hesse at secondary eigenvalue \(79/200\) | Coordinates | \(>51/1000\) | \(4/5\) |
| B2 rank-one Hesse | Fourier | \(1/4\) | \(1\) |
| B3 archive at \(m=63/100\) | Coordinates | \(>79/1000\) | \(413/500\) |
| B4 Gurvits Weyl frame, isotropic contact costs | Coordinates | \(>17/250\) | \(409/500\) |
| B4 squared-determinant frame, isotropic contact costs | Coordinates | \(>117/500\) | \(123/125\) |

For B2 mixed the larger eigenvector is the missing coordinate, and the other lies in the contact plane. B3 uses the archived three plane masses, group-constant cost eigenvalues and trace normalization. Its second supported coordinate has phase \(+\omega^t\) as in the archived vector realization. B4 archives fix the rays. This gate chooses \(A_i=(I-P_i)/2\) on both B4 frames. The Weyl fixture is exactly tight, and the squared-determinant fixture replays its rational Newton enclosure. A numerical scan over polar triples supplied candidate passing bases. The verifier uses Gram–Schmidt on integer vectors and outward-rounded rational estimates for their scores.

For B1 at \(t_3\), take the polar basis of the zero-indexed Hesse labels \((1,7,8)\). Their cyclic product of vector inner products has modulus \(1/8\) and real part \(1/16\), as the exact check verifies. Rephase to make the ray Gram matrix circulant with each oriented edge of phase \(\pm\pi/9\). Its eigenvalues are \(1+\cos(\pi/9+2\pi k/3)\). The mean of their positive square roots is \(2\sqrt2\cos(\pi/18)/3\): the absolute cosines at \(\pi/18,7\pi/18,13\pi/18\) sum to \(2\cos(\pi/18)\). The diagonal of the square root is constant by circulancy. The squared contact overlap of each polar slot is therefore \(4(1+\cos(\pi/9))/9\), giving labeled score \(t_3-v\) exactly. For B2 through B4 the tabulated thresholds follow from the affine slope \(-\sum_r s_{a_r}/3\) of the passing score. These thresholds exceed \(t_3<397/500\). The listed losing bases keep their signs from \(3/4\) to \(t_3\).

The obstruction precedes any size wall. A proof with finite moment cones needs an argument linking candidate bases to the contact data and imposing all their failures as simultaneous necessary conditions. The chosen-basis SDP certifies no improvement over \(0.631\) or \(0.708\).
