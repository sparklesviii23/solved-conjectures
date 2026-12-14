# The two integral branches force all interior prefix letters to be multiples of three

For Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. In the four-color diagonal-gauge problem of gauge.md and gomega.md consider the first mismatch
\[
                    U a V,\quad U b V',\qquad
                    U=f_1\ldots f_p,\quad 0<a<b.
\]
The words start differently from h and end differently from t, where $h,t\in\{0,1\}$. Let $S=\sum f_i+a$. The results in inventory.md, dif.md and adic.md give $p\ge1$, $a\ge9$, $3\mid a,b$, equal inventories and common trailing zero count.

**Proposition.** Every $f_i$ with $2\le i\le p$ is divisible by three. Likewise from the opposite end, independently. Thus an internal letter 1 or 2 cannot occur before the first disagreement, regardless of any zero stretches.

By plucker.md we need only consider $f_1\equiv h\bmod3$, so the first letter $f=f_1$ satisfies $f\ge3+h$. Suppose that $j\ge2$ is the last nonmultiple in U, and put $N=S-h$. Write $v$ for the valuation at $\pi=\omega-1$, $\omega$ a primitive cube root and $v(3)=2$.

## 1. The integral chart and its eigenvectors

Use the local ring of adic.md with the unramified extension adjoining a square root of $-1$:
\[
 {\cal R}=\mathbb Z_3[i][[H]][e]/(e^2-eH+3(1+e)),\quad
                q=1+e,\qquad e(H-e)=3q .
\]
It is a domain by the embedding in adic.md §1 (the cube-root extension remains quadratic). The associated primes e and $H-e$ of 3 are nonassociate: their quotients are the domains $\mathbb F_9[[H]]$ with $e=0,H$ respectively. Also H is prime, with quotient $\mathbb Z_3[i,\omega]$. In particular factors at these three primes may be combined or cancelled elementarily. Evaluating at $H=0$ sends e and $H-e$ to $\pm\pi$. Write $\mathfrak m=(H,e)$.

Scale the phase transfer by $e^{-h}$ to get
\[
 T=(J-I)\operatorname{diag}(d_c),\qquad
 d_c=q^c b_c^h,\qquad b=(qH,H+q+q^2,H+q^2,H).
\]
Use P coordinates 1,2 and Q coordinates 0,3. We describe right and left eigenbases over $\mathcal R$, invertible even modulo $\mathfrak m$. Label the modes $*,\circ,+,-$. In the notation of adic.md §2, the normalized row $\rho_*=\mathbf1^\top-3x_*^\top$ has right vector $p_*$ proportional to $(s_{h,c}/(1-\mu s_{h,c}))_c$. Hence $\rho_*\equiv\mathbf1^\top$ modulo 3, $p_*$ is nonzero with coordinate sum a unit, and
\[
 s_g=(q^{-g},H^g/(q b_1^g),H^g/(q^2 b_2^g),q^{-3})^\top,\qquad
               x_*\equiv u_h:=s_h/\sum_c s_{h,c}\pmod3.
\]
Here $\mu\in3\mathcal R$.

For $h=1$, the two big eigenvalues lift $\pm i$ by the characteristic polynomial, with P restrictions of the left rows forming the left eigenbasis of $(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix})$ modulo $\mathfrak m$. The Q components of these left rows vanish there. Both right vectors therefore have independent P projections, and their Q coordinates are both the sum of the P entries modulo $\mathfrak m$. For the two small modes use $\lambda=H\alpha$. The Schur equation on Q at $H=0$ is the eigenvalue equation for
\[
               \begin{pmatrix}-2q&-q^3\\-q&-2q^3\end{pmatrix}.
\]
Indeed the P block is invertible and the Q columns have a factor H. At $\mathfrak m$ the two slopes are $0,-1$, with independent right Q limits $(1,1)^\top,(1,-1)^\top$, and zero P parts. Thus the slopes and right vectors lift by simple-root Hensel and the invertible P block. The slope $-1$ labels $\circ$.

For $h=0$, set $\lambda=-1+eL$, $a_c=(q^c-1)/e$. Dividing the characteristic polynomial by $e^3$ gives
\[
      e\prod_c(L+a_c)-\sum_c q^c\prod_{d\ne c}(L+a_d).
\]
Modulo $\mathfrak m$ this is $-L^3-L$, with simple roots $0,\pm i$. The latter two give right vectors with entries $1/(L+a_c)$ and left rows with entries $q^c/(L+a_c)$. Their P projections are independent; neither left line is $(1,1)$, and each right vector has both Q coordinates equal to the sum of its P coordinates modulo $\mathfrak m$. At the zero lift, label $\circ$, take $p_{\circ,0}=1$ and P entries $L/(L+a_c)$. The remaining component is determined from
$\lambda\sum_c p_{\circ,c}=3(\lambda+1)$ and reduces to $-1$. The four right vectors are independent modulo $\mathfrak m$: the three near $-1$ span the coordinate-sum-zero space there and $p_*$ lies outside it. A left row for $\circ$ can also be obtained by multiplying its entries by $q^c$.

In either case write $p_\circ$ normalized by $p_{\circ,0}=1$. Modulo the prime e, not just $\mathfrak m$, $p_\circ=(1,0,0,-1)^\top$. For h=0 use the zero lift $L\equiv0$ modulo e; for h=1 use Q symmetry at $e=0$ and the eigenvalue $-H$, with distinct slope. All other right eigenvectors are Q-symmetric modulo e, including the big vectors of both phases. Thus the inverse-basis left row for $\circ$ is Q-antisymmetric modulo e. These facts for h=0 can also be read directly from the displayed formulas for the near $-1$ modes.

## 2. Orders of an inverse ratio

From adic.md take the projective inverse covector $\rho(W)=\mathbf1^\top-3x(W)^\top$ using the right phase's star mode as terminal row. Set
\[
                  Z(W)=\frac{\rho(W)p_\circ}{\rho(W)p_*}.
\]
The denominator is a unit. The left eigenvectors and right eigenvectors in this ratio belong to the left phase h, while the inverse transfer begins on the right. The common p steps imply
\[
      Z(W')-Z(W)\in3^{p+1}\mathcal R,\quad
      Z(W)=\frac{-3(x(W)-x_*)^\top p_\circ}{\rho(W)p_*}.
\]
We claim its orders at the two primes are
\[
                  \operatorname{ord}_{H-e} Z(W)=1,\qquad
                  \operatorname{ord}_{e} Z(W)=2.                \tag{1}
\]

At $e=H$ reduce $x(W),x_*$ modulo 3 to $u_f,u_h$. In this residue field the unscaled $q=1+H$ is transcendental, and the scalings by $e$ cancel from the normalized inverse diagonal. The surviving eigenvector is one of the three nonzero modes of gauge.md §1. Hence $(u_f-u_h)^\top p_\circ\ne0$ by its formula (2).

At $e=0$ the paired Q coordinates coincide for all normalized x's. In particular the error $(x(W)-u_f)/3$ has coincident Q coordinates modulo e by the exact recurrence (2) of adic.md: this quotient is a unit multiple of the componentwise product of $s_f$ with a vector obtained by subtracting a common scalar from the next x vector. The same holds for $(x_*-u_h)/3$ by the star fixed point. Thus their contributions after multiplication by $3p_\circ^\top$ are zero modulo $e^2$. To compute $(u_f-u_h)^\top p_\circ/e$ modulo e, work in the fraction field of the branch so H may be inverted.

For h=1 let $\kappa=\sum_c d_c p_{\circ,c}$. The eigenvector equation is $(\lambda+d_c)p_{\circ,c}=\kappa$. Since the Q entries start at $1,-1$, subtraction gives $\kappa=eH/2+O(e^2)$. Hence the P entries start at $(-eH/2,eH/2)$, in P order, and the Q sum vanishes modulo $e^2$ since $\lambda\sum_c p_{\circ,c}=3\kappa$. For $g\equiv1\bmod3$ set $A_g=(H/(H-1))^g$, $B_g=(H/(H+1))^g$. Then
\[
          u_g^\top p_\circ/e\equiv
         \frac{-1+(H/2)(B_g-A_g)}{2+A_g+B_g}\pmod e.
\]
This equals 1 for $g=1$ but differs from 1 for every $g=f\ge4$: subtracting the denominator from the numerator gives $H^f((H-1)^{1-f}-(H+1)^{1-f})$, nonzero.

For h=0 the zero lift gives $L\equiv0\bmod e$. The Q difference of the $a_c$ is governed by $a_3=(q^3-1)/e=eH$. Using $p_{\circ,3}\equiv-1$ in $(L+a_c)p_{\circ,c}=L$ gives $L=-eH/2+O(e^2)$. Thus again the P entries start at $(-eH/2,eH/2)$ with Q sum vanishing modulo $e^2$. For $g\equiv0\bmod3$ one obtains
\[
          u_g^\top p_\circ/e\equiv
         \frac{(H/2)(B_g-A_g)}{2+A_g+B_g}\pmod e,
\]
which vanishes for $g=0$ and is nonzero for every $g=f\ge3$. This proves (1). All the displayed first-order calculations use $3=e(H-e)/q$, so terms with a factor $3e$ vanish modulo $e^2$.

## 3. Integral minor comparison

Use as incoming plane on the right the two big ($+,-$) right columns of the right phase. Modulo $\mathfrak m$ their P matrix is invertible and both Q rows are the sum of the P rows. Hence a common terminal power of A preserves this graph modulo $\mathfrak m$, since $J-I$ acts as minus identity on the coordinate-sum-zero space there. All following graph steps of gomega.md §1 are integral: the two middle b coordinates are units and each $V_l$ is invertible modulo $\mathfrak m$ by $(J-I)^l\equiv(-1)^{l-1}(J-I)$. Remove the initial $T_h$ by row scaling. The resulting graph G has order at least $f-h\ge3$ in H, and at $e=0$ it has identical Q rows by symmetry.

Project the matrix of this graph (identity in P) against the left rows. For $\circ$ divide this projection by e, and additionally by H if $h=0$. The divisions are integral: e by the Q symmetry modulo e, and H in phase 0 by the dark root tending to $-1$ and the vanishing graph. The four rows thus obtained have the following properties at $\mathfrak m$:
* the star row is $(1,1)$; both big rows are independent and neither parallel to the star;
* the $\circ$ row is nonzero. In phase 0 the polynomial lift above has $L/(eH)\equiv-1/2$ modulo $\mathfrak m$ by $(L+eH)p_{\circ,3}=L$. The P entries of the divided left row are consequently $(-1/2,1/2)$ there, and $G/(eH)$ need not be formed: the Q-antisymmetric product with G is divisible by $eH^3$. In phase 1 use $H=0$ and then reduce modulo $\pi$. The small $\circ$ left row, normalized to have P entries 1, has Q sum $-1$ and Q ratio of valuation $-1$ as in plucker.md §4. Its Q entries thus have valuation $-1$, so when initially taken as an integral primitive row of the inverse basis its P entries have valuation 1, exactly cancelled by division by e.

Choose either big row independent of the divided $\circ$ row modulo $\mathfrak m$. The two minors against that big row, using the star and the divided $\circ$, are units. Their ratios across the two words give the relative diagonal gauge $C_\circ/C_*$ (or its reciprocal) by gomega.md §1. Hence that relative ratio is a unit of $\mathcal R$. Since the terminal row of the inverse covector is a fixed eigenrow, for one choice of reciprocal, say $\Gamma$, we have exactly
\[
                           Z(W')=\Gamma Z(W).
\]
By (1) and the common-prefix contraction, $\Gamma-1$ is divisible by $e^{p-1}(H-e)^p$. Consequently its first nonzero H coefficient has valuation **at least $2p-1$** at $\pi$: powers of H are relatively prime as factors to the two primes, so one may remove all of them before specializing $H=0$.

## 4. The contradiction

The computation (4),(5) of plucker.md applies with these two incoming columns: the mismatch starts with an even Q column, each intervening positive gap of length l multiplies its even part by $3^l/\det V_l$ and its odd part by $(-1)^l$. Thus, before left projection, the graph difference starts at order $N=S-h$ with a column u and row r satisfying
\[
          v(u_0-u_3)=1+2(p+1-j),\qquad v(r_1)=v(r_2)=0 .
\]
All these valuations refer to the parameter H, not $\beta$. In phase 0 the three ordinary projections force their relative coefficients to be one modulo $H^N$. At order $N-1$ the normalized dark projection changes by $(u_0-u_3)r/e$ up to a unit, while its leading row has minimum valuation 0 after the divisions of §3. This forces the relative gauge coefficient of $\circ$ to star at that order to have valuation $2(p+1-j)$. In phase 1 the two small projections, both normalized to P row $(1,1)$, have identical leading rows. Their difference of variations at order N is $(u_0-u_3)r$ times half the difference of the two Q ratios, up to sign. This gives the same valuation $2(p+1-j)$ by the valuation $-1$ of the ratio difference. These are exactly the comparisons in plucker.md §§3–4; deriving the graph valuation there needs only $j>1$, not the ordering of the two exceptional indices used in that note's final contradiction.

For $j\ge2$ this contradicts §3. This proves the proposition.
