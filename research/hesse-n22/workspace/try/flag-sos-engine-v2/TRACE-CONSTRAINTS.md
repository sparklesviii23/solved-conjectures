# Three-label constraints and physical replay

Write \(P_i=\psi_i\psi_i^*\), \(Q_i=I-P_i\), \(s_i=\operatorname{tr}A_i\), \(q_i=\operatorname{tr}A_i^2\), \(x_{ij}=\operatorname{tr}P_iP_j\), and \(a_{ij}=\operatorname{tr}P_iA_j\). The frame satisfies \(\sum c_iP_i=I\), \(A_iP_i=0\), and \(\sum c_i s_i=3\). Every expectation below is over independent draws with probabilities \(\pi_i=c_i/3\). For a basis with assigned labels the failure condition is that the total cost is at least \(t\) times the sum of the assigned traces, where \(t=(1-v)/3\).

## Planting and auxiliary measurements

Use the exact rational qubit visibility \(w=81649658/10^8\), which is below \(\sqrt{2/3}\), and put \(\ell=(1-w)/2\) and \(K=w+\ell\). The compressed frame effects \(c_jQ_iP_jQ_i\) sum to \(Q_i\). Their costs before qubit depolarization are \(c_jx_{ij}a_{ij}\) because the contact cost kills \(\psi_j\). Their traces are \(c_j(1-x_{ij})\). Planting \(\psi_i\) costs zero. The resulting failure gap for pivot \(i\) is

\[
 3(\ell-t)-t s_i+3\mathbb E_j[K x_{ij} a_{ij}+(t-\ell)x_{ij}s_j-\ell a_{ij}].
\]

Multiplying by \(s_i^r\), then averaging, implements \(r=0,1,2\) and clears the positive normalization of each pivot law.

For a full auxiliary POVM \(X=(X_j)\), put \(b=s_j-a_{ij}\) and \(\mu=\operatorname{tr}(Q_i X_j)\). The positive complementary effects \(\mu Q_i-Q_i X_jQ_i\) have trace \(\mu\) and sum to \(Q_i\). The score gap is

\[
 -t s_i+\sum_j\big[(K b-t s_j)\mu-w\operatorname{tr}(Q_i A_j Q_i X_j)\big].
\]

For \(X_j=c_jQ_j/2\), the mass is \(c_j(1+x_{ij})/2\) and the pairing is \(c_j[s_j-(1+x_{ij})a_{ij}]/2\). Substitution gives the anti-ray constraints used in the hierarchy. Define \(G=\sum c_j A_j\). The cost family \(X_j=\pi_j(A_j+I-G/3)\) is also a POVM since \(G\preceq 3I\) and \(\sum_j X_j=I\). For this family, expanding the pairing produces the three-label terms \(\operatorname{tr}(A_jA_k)\), \(\operatorname{Re}\operatorname{tr}(P_iA_jA_k)\), and \(a_{ij}a_{ik}\) in addition to two-label moments. The independent replay evaluates its score directly.

## Switched column and variance

Assign label \(i\) to the first column \(\psi_i\), label \(j\) to any unit vector in the complement, and label \(k\) to the remaining column. Failure for every complementary direction implies

\[
 Q_i(A_k-A_j)Q_i\preceq [s_k-a_{ik}-t(s_i+s_j+s_k)]Q_i.
\]

Testing this on \(\psi_j\) after compression and expanding gives

\[
 (1-x_{ij})[s_k-t(s_i+s_j+s_k)]-a_{ik}-a_{jk}
 +2\operatorname{Re}\operatorname{tr}(P_iP_j A_k)+x_{ij}a_{ij}\ge 0.
\]

The formula applies to parallel rays too. Every nonnegative scalar weight may localize the inequality.

Binary failure for both orders of two labels bounds \(B=A_j-A_i\) between \(-kI\) and \(hI\), with \(h=(1-2t)s_j-t s_i\) and \(k=(1-2t)s_i-t s_j\). The positive product \((hI-B)(B+kI)\) evaluated at \(\psi_i\) gives \(\operatorname{tr}(P_iA_j^2)\le hk+(h-k)a_{ij}\). Averaging over \(i\) contracts the left side to \(q_j/3\).

## Local exact ternary lift

There is an exact local feasibility formulation with auxiliary variables. A three-outcome qutrit POVM with trace one for each effect is a mixture of labeled orthonormal bases. If all three effects in an extremal point had rank at least two, each support would allow at least three real dimensions of traceless perturbations. The nine total dimensions exceed the eight-dimensional completeness constraint. If some effect has rank one, its unit trace makes it a projector. The other effects commute on the complementary plane and are a mixture of the two label orders of a common eigenbasis.

For fixed labels \(i,j,k\), the minimum basis cost is therefore the minimum cost of a unit-trace three-effect POVM. Its dual maximizes \(\operatorname{tr}H+\sum_a y_a\) subject to \(H+y_aI\preceq A_a\) for \(a\in\{i,j,k\}\), with repeated positions counted separately. Interior feasible effects \(I/3\) and strict dual feasibility give attainment and equality of values. Normalize \(\sum_a y_a=0\) by shifting a common scalar between \(H\) and \(y\). For any tuple failing on those labels, subtract a nonnegative multiple of \(I\) from \(H\) to make \(\operatorname{tr}H=t(s_i+s_j+s_k)\).

With \(T=[\psi_i,\psi_j,\psi_k]\), define \(G=T^*T\), \(D_a=T^*A_aT\), \(\beta=t(s_i+s_j+s_k)/3\), and \(Z=T^*(H-\beta I)T\). The exact reduced constraints are

\[
 D_a-(y_a+\beta)G-Z\succeq 0,\qquad
 \sum_a y_a=0,\qquad \operatorname{tr}(\operatorname{adj}(G)Z)=0.
\]

They follow from \(T\operatorname{adj}(G)T^*=\det(G)I\) and are equivalent to the local dual when \(T\) is invertible. They remain necessary for singular triples. The equality is cubic in the lifted matrix entries. Under rephasing of the columns all the matrices transform by the same diagonal-unitary conjugation. This lift lives in `triple_lift.py` with physical witnesses. The averaged production model instead uses scalar switched-column and polar constraints.

The purity-hull theorem gives an existential PSD block using real weights \(w_i\ge0\) with \(\sum_i w_i s_i=1\). Set \(V=\sum_i w_iA_i\) and let \(u\) be the vector of real and imaginary parts of its entries. The matrix

\[
 \begin{bmatrix}1/2 & u^{\mathsf T}\\ u & I\end{bmatrix}
\]

is PSD exactly when \(\operatorname{tr}V^2\le1/2\). This is an affine formulation of hull membership at the operator level. It uses a tuple-dependent mixing law. `triple_lift.py` constructs and validates the witnesses separately from the averaged production model.

## Phase-aware and symmetric-cube blocks

Let \(G_{ab}=\langle\psi_a,\psi_b\rangle\), and write \(B=\operatorname{tr}(P_iP_jP_k)\). The Gram matrix of \(\psi_i,\overline{G_{ij}}\psi_j,\overline{G_{ik}}\psi_k\) is

\[
 \begin{bmatrix}
 1 & x_{ij} & x_{ik}\\
 x_{ij} & x_{ij} & B\\
 x_{ik} & \overline{B} & x_{ik}
 \end{bmatrix}\succeq0,
 \qquad |B|^2=x_{ij}x_{jk}x_{ik}.
\]

The combined phase-aware model uses a realification and stores \(|\operatorname{Im}B|\). Complex conjugation preserves positive semidefiniteness, so replacing the imaginary part by its absolute value is valid. On frames with real representatives in a common coordinate system, each ordinary polar basis has real representatives and tests only the real part of Hermitian costs. The direct polar replay checks this identity on the applicable archived fixtures, including the five real tetrahedral anisotropies, which all have polar visibility \(8/9\).

The frame operator \(T=\sum_i c_iP_i^{\otimes 3}\) on \(\operatorname{Sym}^3(\mathbb C^3)\) satisfies \(0\preceq T\preceq I\) by comparison with \(\sum_i c_iP_i\otimes I\otimes I=I\). For \(m_r=\operatorname{tr}(T^r)\), the two \(10\times10\) Gram blocks with entries \(m_{r+s+1}\) and \(m_{r+s}-m_{r+s+1}\) are positive semidefinite. They are Gram matrices of scalar polynomials on the eigenvalues, with respective weights \(\lambda\) and \(1-\lambda\). The entries \(m_0,m_1,m_2,m_3\) reduce to \(10,3,9\mathbb E x_{ij}^3,27\mathbb E[4(\operatorname{Re}B)^3-3(\operatorname{Re}B)x_{ij}x_{jk}x_{ik}]\). The gate evaluates the higher powers on the explicit symmetric frame matrix, including exact rational evaluation of both rare-label tuples.

## Conditional volume leakage

For an independent triple, let \(G=T^*T\) be its ray Gram matrix and \(U=T G^{-1/2}\) the ordinary polar basis. The squared overlap of column \(u_i\) with \(\psi_i\) is \(((\sqrt G)_{ii})^2\). Apply Hölder to the spectral measure of \(G\) at coordinate \(i\). Its mean eigenvalue is one and its second moment is \(1+x_{ij}+x_{ik}\). Thus

\[
 1=(\mathbb E\lambda)^3\le (\mathbb E\sqrt\lambda)^2\,\mathbb E\lambda^2,
 \qquad 1-|\langle\psi_i,u_i\rangle|^2\le f(x_{ij}+x_{ik}),
 \quad f(u)=\frac u{1+u}.
\]

Let \(d_{ijk}=\det G\). Parseval gives \(\mathbb E_k d_{ijk}=(1-x_{ij})/3\) and \(\mathbb E_{jk}d_{ijk}=2/9\). Under the conditional volume law with \(i\) fixed, the mean of \(x_{ij}+x_{ik}\) is \(\sum_j c_j x_{ij}(1-x_{ij})\). Cauchy–Schwarz on \(j\ne i\) bounds this by \(2(1-c_i)/(3-c_i)\), using \(\sum_{j\ne i}c_j x_{ij}=1-c_i\) and \(\sum_{j\ne i}c_j=3-c_i\). Since \(f\) is concave and increasing, Jensen bounds the conditional leakage by \(2(1-c_i)/(5-3c_i)\). This concave function of \(c_i\) is bounded above by its tangent \(5/12-c_i/4\) at \(c_i=1/3\).

Set \(g_i=\sqrt{2q_i-s_i^2}\), so \(\|A_i\|=(s_i+g_i)/2\) on the complement. Multiplying the conditional leakage by this norm and by \(2/9\), then averaging over \(i\), gives the production constraint

\[
 \mathbb E_{ijk} pc_{ijk}\le\frac19\mathbb E_i\big[(s_i+g_i)(5/12-3\pi_i/4)\big],
 \qquad pc_{ijk}=d_{ijk}\operatorname{tr}(A_i u_i u_i^*).
\]

The determinant makes the contribution zero for dependent triples. On the rational feasible moment assignment in `primal_certificate_075.json`, which satisfies `combined-exact-polar-traces` at visibility \(3/4\), the new block equals \(-463954286025246499/10800000000000000000\). The separate exact Hesse pseudomoment satisfies the older `combined-product` relaxation. Two polynomial identities for `pu` eliminate it, with respective nonzero residuals \(339190534603/32000000000000\) and \(980723067057/256000000000000\). Both exclusions are replayed by `verify_pseudo_hesse.pyz` using exact arithmetic from an empty directory.

## Replay

- `uv run --with numpy python try/flag-sos-engine-v2/check_model_v2.py --stage combined-conditional-volume` checks the production model's structural equalities and PSD blocks, including the archived v1 constraints. The two rare-label fixtures use exact rational moments and rational PSD checks to avoid cancellation. Their exact-polar scalars use narrow rational enclosures.
- `uv run --with numpy python try/flag-sos-engine-v2/check_polar_tuples.py` compares the polynomial envelope with the actual polar cost on each available physical tuple.
- `uv run --with numpy python try/flag-sos-engine-v2/tuple_checks.py` independently checks Parseval and Gram identities, mixed-word contractions, score expansions, the local ternary lift, and the hull witnesses. Homogeneous cost constraints use bounded trace scale in this independent floating-point replay.

The corpus has 28 named original fixtures, 168 archived contacts, and four benchmark aliases or independent constructions. Failure conditions are conditional on lack of a passing basis, so a negative failure-test value is a valid exclusion. Structural tests apply to all 200 tuples. The isotropic Hesse contact satisfies every production failure condition at \(v=.793129\). At \(v=.75\) the anisotropy-.5 Hesse contact has exact-volume-polar gap approximately \(-.043128413857272\). The determinant-weighted average of intended labels has visibility \(t_3\) on this tuple. Individual triples can have higher visibility for these anisotropic costs. In the ordering of `polar_cut.py`, the triple \((0,1,3)\) has a rational polar cost upper bound \(194058508807030083991265511/1024000000000000000000000000<.19\).
