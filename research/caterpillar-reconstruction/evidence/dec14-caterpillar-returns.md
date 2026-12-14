# Arbitrary two-site returns between two long phases: mixed endpoints

Partial theorem for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. Dependencies: dec14-caterpillar-duophase.md, duoinverse.md, duoends.md and duobudget.md. All data used are available at \(t=1\).

**Theorem.** In pendant-count notation, begin with one singleton 1 and a long run of 0, and end with a long run of 1. Between successive long runs use any of these rules:

* change phase, adjoining the runs directly;
* stay in phase 0, putting the two sites \(11\) between the runs;
* stay in phase 1, putting \(00\) or \(22\) between the runs.

These rules may be used in any order and with any multiplicities compatible with the endpoint types. If the number of long runs is r and every long run has length greater than \(\exp(Cr^2)\) for a sufficiently large absolute C, then the tree is distinguished among **all** caterpillars by the single four-color scalar. In particular the number of short clusters of all three kinds may be unbounded, and the tree need not be subcubic.

## 1. Setting up the inverse

By duobudget with \(k=0\), every rival has exactly the same inventory of the four join types and of the endpoint types. Hence it too can be oriented with the singleton cap on the left and the long occupied phase on the right. We have the grouped sums of duophase §4 at strictly positive integral directions for all long runs. It suffices here to use the **scalar** mass in each mode, summing over the two components. The two orientations of the word will again be denoted by superscripts \(+,-\); the positive mode has label + when used as a mode index.

Use the setup and notation of duoinverse §§1–2. The step path has horizontal unit steps on a phase-0 segment and vertical ones on a phase-1 segment. Its total direction is T. At a direct phase change at u the signed turn is \(s_u=1\) or \(-1\), respectively for horizontal to vertical and the reverse. A same-phase return has \(s_u=0\), and so does an interior point of a long direction segment. For a return in phase h, write c for the letter in the two-site word cc. Thus
\((h,c)=(0,1),(1,0),(1,2)\). The local factor in a summand of the grouped identity is the matrix entry
\[
         J_{ij}(h,c)=\langle\psi_{h,i}, T_c^2\psi_{h,j}\rangle .
\]
All eigenvectors and matrices in the proof use the centered palette of duoinverse §1, now with every \(T_c\) divided by \(3^c\). Changes of this normalization are common factors by total charge. Put
\[
 a_h=1-h/3,\qquad
 \rho(0,1)=-2,\quad \rho(1,0)=4/3,\quad \rho(1,2)=-28/9 .
\]
Write \(\rho_u\) for this number at a return, zero elsewhere. A cut means any turn or return. A switch means a change in the assigned **mode**, not necessarily in the phase.

For distinct negative labels i,j set \(d_{ij}=\alpha_i-\alpha_j,\ h_{ij}=\sqrt{C_i C_j}/d_{ij}\) as in duoinverse. At turns use the entries from duoinverse (2). For returns the necessary expansions are
\[
\begin{split}
 J_{ii}&=1+2a_c\alpha_i z+O(z^2),\qquad J_{++}=9+O(z^2),\\
 J_{ij}&=\sqrt{C_i C_j}\,\rho z^2+O(z^3),\\
 J_{+,i}=J_{i,+}&=-8(c-h)\,\mathrm i\sqrt{C_i/12}\,z+O(z^2).
\end{split}                                                        \tag{1}
\]
Here \(\mathrm i^2=-1\). To verify them let \(V=\operatorname{diag}((S-x_i)/3)\), \(e=c-h\), \(u=-e/3,\ v=e(e-4)/18\). Then \(T_c=T_h V^e\), and \(V^e\) has expansion \(1+u\gamma z+(v\gamma^2+\text{constant})z^2+\cdots\). In the phase h basis write \(U_{ij}=\langle\psi_{h,i}, V^e\psi_{h,j}\rangle\). The left vector in this pairing is \(\psi_{h,i}^\top G_h/\lambda_{h,i}\). Hence
\[
 \begin{split}
 U_{ii}&=1+u\alpha_i z+O(z^2),\\
 U_{i,+}&=-2\mathrm i\sqrt{3 C_i}\,u z+O(z^2),\qquad
 U_{+,j}=2\mathrm i\sqrt{C_j/3}\,u z+O(z^2),\\
 U_{ij}&=\sqrt{C_i C_j}\,[4v+u(a_h-4 b_h/a_h)]z^2+O(z^3)
 \end{split}
\]
where \(b_0=1/2,b_1=0\). In the last line use the first corrections to the two w-vectors in duoinverse §1. In detail \(\sum\gamma w_i w_j=0,\ \sum\gamma^2 w_i w_j=4,\ \sum\gamma w_i^2 w_j=\alpha_i/(C_i d_{ij})\); hence the two corrections together contribute \(u(-4b_h/a_h-3a_h)\), to add to \(4(v+ua_h)\). Now \(J_{ij}=\sum_m\lambda_{h,i} U_{im}\lambda_{h,m} U_{mj}\); the distinct-negative leading bracket is \(8v+2u(a_h-4b_h/a_h)-12u^2=\rho\). This gives (1).

## 2. First variation and a translation law

Every same-negative diagonal is one at zero, and a change of negative mode costs one order at a turn but two at a return. Thus the leading comparisons using two negative modes (order three) and three negative modes (order four) in duoinverse §2 are unchanged. In particular the signed sum \(s_u^++s_u^-\) is known, as is relation (5) there with
\[
               s_u^+=s_u,\qquad s_u^-=-s_{T-u},\qquad
               x_u=s_u^+-s_u^-=x_{T-u}.
\]
The direction reconstruction of duoends §2 applies verbatim: starting in opposite directions, the step sequences are individually fixed. This identifies the turns, though not yet the same-phase cuts.

At a cut let Z count the true sites strictly before it, plus one if it is a return; in other words, take a return's midpoint. Count only the long runs and inserted two-site motifs, not the external singleton cap. Let X be the analogous cumulative slope length weighting each site e by \(a_e\). Extend products involving \(s_u,\rho_u\) by zero at noncuts. The totals of X and Z agree on the two words, by the common charges and the return counts. Write \(\Delta\) for original minus rival, and put
\[
             \delta_u=\Delta(s_u X_u+\rho_u).
\]
Then
\[
             \delta_{T-u}=-\delta_u,\qquad
             \delta_u\ne0\ \Longrightarrow\
                 x_{u+v}=x_v\quad (0<v<T-u).                       \tag{2}
\]
For the first equation use relative order one in the two-negative comparison. When the single switch is at a turn, with mode i through mass u and mode j beyond, the length variation at the next order, after dividing by the leading endpoint factors, common signs, and \(h_{ij}z\), is \(d_{ij} s_u\Delta X_u\). The first derivative within an unswitched return is exactly that of two sites of slope \(a_c\) by (1). A switch newly taken at a return contributes \(d_{ij}\Delta\rho_u\). Two switches at this precision are leading turn terms only, and are fixed. The other orientation has the same leading endpoint multiplier, so the sum of the two variations is zero. Since \(s^-=-s_{T-u}\) and \(\rho^-=\rho_{T-u}\), this is the first equation.

For the second use three distinct negative labels i,j,k with positive masses u,v,w of sum T. At order five, divide out common leading factors as in duoinverse §3. The first variation from order i,j,k is proportional to
\[
 -\frac{d_{ij}\delta_u s_w^-+
             d_{kj}s_u^+\delta_{T-w}}
             {d_{ij}d_{jk}} .
\]
This includes the case of a single return and single turn switch by exactly the same cancellation of \(d_{ij}\) as above. Contributions from three switches use only known turns. Adding all orders and using the first equation gives the same cyclic combination as duoinverse §3. Permuting the labels therefore gives (2).

Here is an extra consequence needed when a same-phase cut agrees in type but not position. If **neither orientation turns at b**, and its return type (including absence) in each orientation agrees separately with the rival there, then
\[
                 \Delta\sum_{\pm}\rho_b^\pm X_b^\pm=0.          \tag{3}
\]
To check the relative order two in the two-negative comparison, the one-switch terms at b are returns only. Their next variation after the same normalization is \(d_{ij}^2\) times the left side of (3), since each fixed local return coefficient and each local endpoint correction cancels. In the expressions for X the half-return at the switch does not change between the two candidates. The only other potential variation at this order comes from two switches. Define
\[
       N_v=\sum_{l-k=v}(s_k\delta_l-\delta_k s_l).
\]
The two-switch terms give \(-C_j N_b+C_i N_{T-b}\): as in duoinverse §4, the length derivative for two turns gives \(s_k s_l(\Delta X_l-\Delta X_k)\) inside \(N_v\); replacing either turn by a return gives \(s_k\Delta\rho_l-\Delta\rho_k s_l\) because \(h_{ji}=-h_{ij}\) and (1). By (2),
\[
             N_{T-v}=-\sum_{k+l=v}\delta_k x_l
                       =-x_v \sum_{k<v}\delta_k .
\]
At \(v=b,T-b\) both vanish, proving (3).

## 3. Physical convolution and the first discrepancy

Use the normalized order-two coefficient for one negative mode and the positive mode. The convolution (11) of duoinverse still holds, with constants \(-1/3,-2\) on the horizontal and vertical ends respectively by duoends, and with interior coefficients
\[
              P_u=\omega_u^+(-3)^{Z_u^+},\quad
              Q_u=\omega_u^-(-3)^{Z_u^-},
\qquad
       \omega_u=
       \begin{cases}
         s_u &\text{at a turn},\\
         8(c-h)/3 &\text{at a return},\\
         0 &\text{otherwise}.
       \end{cases}
\]
Use the same indexing t for the formal polynomial as in duoinverse (11), with \(P_0=-1/3\), \(Q_0=-2\). Indeed an unswitched return in the negative interval contributes \(1/9\) relative to the all-positive assignment. At a boundary return the entry in (1) divided by 9 and by \(\mathrm i\sqrt{C_i/12}z\) gives \(-8(c-h)/9\), equal to the stated weight times the negative factor \(-1/3\) for the one included half. Thus \(P Q=P'Q'\) modulo \(t^T\).

If the words differ, let b be the earliest interior mass, reading both ways, where the presence of a cut, its type, or its Z differs on the rival. If no such b exists, consecutive Z differences, removing the included half-returns, give all true lengths, as claimed. At b the product congruence gives
\[
                         6\Delta P_b=-\Delta Q_b .             \tag{4}
\]
Earlier ordered data agree. Hence at a cut retained in one orientation its change of X is the phase slope of the segment just before the cut times its Z change, when its type is unchanged. We distinguish four cases.

* Both turns. Then \(|\Delta X_b^+|=|\Delta X_b^-|\ne0\) by (2). Let \(\phi(j)=|1-(-3)^j|\). Taking out powers of three from (4) gives \(2\phi(k)=\phi(l)\) where \(k,l\) are the two positive absolute changes in Z. They are equal or in ratio \(2:3\) or \(3:2\), impossible: the only solution to the displayed equation in positive integers is \(k=1,l=2\), by \(\phi(k+1)-2\phi(k)=3^k+3(-1)^k\) and strict increase.
* One turn. A difference on only one orientation cannot satisfy (4), so its X changes. By (2) the other side must change its \(\rho\) by an absolute amount in \(\{2,4/3,28/9,40/9\}\). The last two cannot equal a true integral Z change times 1 or \(2/3\). The first two require a turn Z change of magnitude \(k=2\) or 3 and on the other side a single added or removed return. Stripping powers of three in (4) gives \(2\phi(k)=8\) or \(\phi(k)=16\), both impossible.
* Neither turns, and a type (including absence) changes. By (2) the two changes in \(\rho\) have the same nonzero magnitude. The four displayed magnitudes correspond to four distinct unordered pairs of types: the first three add or remove one marker, the last exchanges \(00\) and \(22\). In the first three cases (4) would give equality of two powers of three with a relative multiplier of six. In the last case the absolute differences of signed powers, after removing the factor \(8/3\), each have 2-adic valuation exactly one: they are sums of two powers of \(-3\) and \(-3\equiv1\bmod4\). This too contradicts (4).
* Neither turns, and the types agree in order. Both positions must then have a genuine return and change their Z, by (4). Stripping powers of three gives \(2\phi(k)=\phi(l)\) again, so the changes have sizes 1 and 2. But (3) requires equal weighted sizes with weights \(|\rho|a_h\) in \(\{2,8/9,56/27\}\), no two in ratio two.

This excludes any first discrepancy and proves the theorem.
