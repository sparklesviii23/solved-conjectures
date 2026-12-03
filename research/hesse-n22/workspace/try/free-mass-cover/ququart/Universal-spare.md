# Every finite ququart POVM is simulable at visibility 0.59

The unrestricted lower bound now reaches **3/5** by combining the spare-line simulator with qutrit recursion and pair certificates. [Proof and standalone verifier](transfer/Transfer.md)

The initial ququart estimate was 0.5669. The improvement uses two changes to the same genuine projective strategy. On independent triples, choose the cheapest report for the available fourth basis vector after seeing it. On repeated proposals, compare removing constant strategies with removing the entire binary branch. Both choices may depend on the separating witness.

## Shared costs and the fourth basis column

Use the physical contact reduction and the ternary simulator in [Centered-stars.md](../../joint-certificates/qutrit-moments/Centered-stars.md). The complementary positive costs obey \(A_iP_i=0\), and the physical ray probabilities obey \(\sum_i p_i P_i=I/4\). There are at most 16 rays and \(0<p_i\le1/4\). Set \(v=59/100\), \(\alpha=(1-v)/4\) and \(k=1/3-\alpha\). Write \(s_i=\operatorname{tr} A_i\). A constant label passes if its cost vanishes. By the archived binary trace test we may assume a largest-to-smallest cost trace ratio of at most \(R=4/(1-v)-3\). Rescale so \(\sum_i p_i s_i=1\) and put \(n=\min_i s_i\). Then \(1/R\le n\le1\) and \(n\le s_i\le Rn\).

For a basis column projector \(Q\), define its cost with label \(a\) as \(h_a(Q)=\operatorname{tr}(A_a Q)-\alpha s_a\). A projective assignment passes if its total cost is nonpositive. On an independently proposed triple of rays, the existing simulator allocates \(3\kappa D\) units of its fourth-column reporting mass to a fresh random label drawn with probabilities \(p\), with \(D\) the Gram determinant. The fourth column spans the complement \(Q\) of the triple. Change just this response to a label minimizing \(h_a(Q)\). This is possible on every realized basis.

Weight the triple distribution by \(D/\mathbb E D\), with \(\mathbb E D=3/8\). The cofactor identity in the ternary simulator gives \(\mathbb E Q=I/4\), marginal \(p_i\) in each of the three slots and \(\mathbb E[Q\mid i\text{ in a given slot}]=(I-P_i)/3\). All three labels are distinct under this measure. Put \(\overline A=\sum_i p_iA_i\), \(\bar h=\sum_a p_a h_a\), \(t_i=\operatorname{tr}(\overline A P_i)\), and
\[
 \Gamma_Q=\bar h(Q)-\min_a h_a(Q),\qquad
 x_i=\mathbb E[\Gamma_Q\mid i\text{ in a given slot}],\qquad
 \Gamma=\sum_i p_ix_i .
\]
The adaptive report saves \((9\kappa/8)\Gamma\) in total cost. We have \(\sum_i p_it_i=1/4\) and \(0\le t_i\le 1-n/4\), since \(A_i\preceq s_i(I-P_i)\) and \(\overline A\preceq (1-n/4)I\). Comparing with a least-trace label and using positivity gives
\[
 \max(0,k(1-n)-t_i/3)\le x_i\le (1-t_i)/3+\alpha(Rn-1).
\]
Indeed \(p\)-averaged cost conditional on \(i\) equals \(k-t_i/3\), and a least-trace label has conditional cost at most \(kn\). A fixed least-trace report also gives \(\Gamma\ge v(1-n)/4\) without conditioning.

Pointwise, \(\Gamma_Q=\sum_a p_a(h_a(Q)-\min h)\) is a sum of nonnegative terms. Retain the three terms with labels in the sampled triple. Given that a slot has label \(i\), its expected \(h_i\) is \(ks_i\) by complementarity. Therefore
\[
 \Gamma\ge 3\sum_i p_i^2\,[k(s_i-1)+t_i/3+x_i].
\]
This is the joint improvement. The three witness-dependent conditional expectations share the same fourth-column minimum.

## Repeated proposals

When the singleton has label \(a\) and the doubled label is \(b\), let \(z=\operatorname{tr}(P_aP_b)\). In the real plane chart write the repeated ray as \(e_0\) and the singleton as \(\sqrt z\,e_0+\sqrt{1-z}\,e_2\). The singleton effect in this branch has diagonal \(d_0,\ell,d_2,\ell\) and only one possible off-diagonal entry, \(\sqrt{z(1-z)}o\), on coordinates 0 and 2. The branch mass is \(3h\). Its singleton effect has trace \(3h+\ell\) and the other effect has trace \(9h-\ell\). All coefficients come from the archived simulator.

Let \(z_a,z_b\in[0,1]\) be each normalized cost's mass on the line in this plane perpendicular to its own kernel. Put \(d_a=(1-z)d_0+zd_2-2z(1-z)o\). The cost of the entire binary branch, divided by \(s_b\), is
\[
 r[\ell-\alpha(3h+\ell)+z_a(d_a-\ell)]
 +3h-\ell-\alpha(9h-\ell)+z_b(\ell-d_2),\qquad r=s_a/s_b .
\]
Alternatively the old simulator can remove constant branches of normalized total cost \(v(ur+m+jz)\) using its certified lower spectral bounds. The exact verifier interpolates a convex mixing fraction on each of 1,344 dyadic intervals of \(z\). Throughout each interval the better of the two recoveries is bounded below by
\[
 a_0r+b_0+c_0z+e_0 z_b(1-z).
\]
The four rational coefficients are in `spare_tangents.json`. Degree-four Bernstein coefficients are checked for all endpoint values of \(r\in[1/R,R]\), \(z_a,z_b\in[0,1]\). The formula is separately affine in these variables. At parallel rays use any common perpendicular chart line, with \(z_b(1-z)=0\). The verification covers both endpoints. If a removed branch itself passes, it already supplies the required projective strategy. Otherwise its removal reduces positive cost.

Let \(h_*\) denote \(h\) on an all-identical triple. Remove that constant branch completely. Summing the new pair bounds with masses \(3p_b^2p_a\) uses \(\sum_a p_a z=1/4\) and \(\sum_a p_a z_b(1-z)=1/4\) for each fixed \(b\). The latter is \(\sum_a p_a\operatorname{tr}(A_bP_a)/s_b\) by complementarity. The resulting collision gain is at least \(\sum_i C(p_i,s_i)\) with
\[
 C(p,s)=3a_0p^2+s\{[3b_0+3(c_0+e_0)/4]p^2+3(vh_*-a_0-b_0-c_0)p^3\}.
\]
The archived alternative is \(C_0(p,s)=3vu p^2+vs(Ap^3+Bp^2)\), where \(A=3(h_*-m-j-u)\), \(B=3(m+j/4)\). Repeated draws have \(D=0\), so these gains and the fresh-label gain occur on disjoint branches.

## Finite certificate

Let \(w\) be the verified visibility of the raw simulator, including its independent fresh label, and \(K_0=9\kappa/8\). Its normalized raw surplus (negative cost) is \(w-v\). For each of ten intervals of \(n\) the certificate provides rational \(\beta,\eta\ge0\), \(0\le\mu\le1\), and three rational slopes \(T_0,T_1,T_2\). The lower bound on total surplus is the sum over all slots of
\[
 (w-v)/16+(1-\mu)C_0(p,s)+\mu C(p,s)
 +K_0[(1-\beta-\eta)px+\beta v(1-n)/64+\eta p^2(3k(s-1)+t+3x)] .
\]
The coefficient of \(px\) may be negative because \(\sum_i p_i x_i=\Gamma\) is an equality. Pad to 16 slots with zero-probability dummy entries. Subtract \(T_0(p-1/16)+T_1(ps-1/16)+T_2(pt-1/64)\) from each term. These linear terms sum to zero. The verifier proves each resulting cubic is strictly positive over \(p\in[0,1/4]\) by rational Bernstein subdivision. For the other variables take each endpoint of the \(n\) interval, each of \(s=n,Rn\), each of \(t=0,3k(1-n),1-n/4\), and the two bounds on \(x\). These are sufficient because the expression is affine in \((n,s,t,x)\) for fixed \(p\) and the admissible cross section has affine vertices between the two \(n\) endpoints. The 240 cubics certify a passing actual projective assignment for every physical cost tuple. The contact reduction proves the unrestricted lower bound.

Run `python3 -IS verify_spare.pyz` using the archive's full path. It includes the unchanged reference simulator, verifies its positivity for all Gram matrices, and checks all new univariate bounds with Python rational arithmetic. The unrestricted ququart Hesse target remains above the certified visibility.

## Fewer contact rays and real measurements

If the contact reduction uses at most \(N\) rays, replace 16 by \(N\) in the padding, constant terms and multiplier identities, including \(64=4N\). The physical trace cap \(p_i\le1/4\) stays the same. The archive verifies a separate policy, interval split and 240 cubics for every row.

| Maximum contact rays | Guaranteed visibility | Covered complex inputs with at most this many reported outcomes |
|---|---:|---:|
| 6 | \(131/200=0.655\) | 3 |
| 8 | \(5/8=0.625\) | 5 |
| 10 | \(61/100=0.61\) | 8 |
| 12 | \(3/5=0.60\) | 11 |
| 16 | \(59/100=0.59\) | Unrestricted |

For the report-count statement, if a witness separates some input, choose a Helstrom-maximizing extremal POVM for that witness on the same report set. For its nonzero report ranks \(r_i\), the supported Hermitian spaces are independent over the reals, since a dependence would give a two-sided feasible perturbation. Thus \(\sum r_i^2\le16\). A spectral refinement supplies at most \(\sum r_i\) rank-one contacts carrying the original report costs. For \(k\) nonzero reports, Cauchy's inequality gives \(\sum r_i\le4\sqrt{k}\), and \((r_i-1)(r_i-2)\ge0\) gives \(3\sum r_i\le16+2k\). Taking integer parts gives the counts in the table. Merging refined labels preserves every valid simulation.

All ququart measurements with jointly real effects in some basis also pass at **0.61**, with arbitrary numbers of reports and arbitrary effect ranks. For any separated real target, average the witness with its complex conjugate. This preserves the target score and can only reduce the projective support. A real Helstrom optimum exists for the averaged witness by conjugation and convexity. Its real spectral contact projectors have a positive resolution of the identity. A vertex of this weight polytope has at most \(4(4+1)/2=10\) positive real projectors. The ten-ray result applies to the resulting physical contacts.

For a common reducing line, the [coherent four-column lift](../../Master-lift.md) and the [unrestricted qutrit guarantee at 0.70](../fixedframe/paircover/Pair-cover.md) give the stronger ququart bound **0.66361698**. Decompose the POVM into its qutrit part and an independent classical response on the line. Lift the qutrit POVM with a sharp flag and postprocess the flag to that response. The transfer formula at \(w=7/10\) uses \(A=1-w+3w^2\), \(B=3-4\sqrt3/5\), \(h=(9w-4)/5-B(1-w)^2/(3A)\), and returns \((4w-h)/(4-h)\). An upper rational enclosure of \(\sqrt3\) suffices for the stated lower bound. This leaves the flagged-Hesse threshold for general qutrit blocks unresolved.
