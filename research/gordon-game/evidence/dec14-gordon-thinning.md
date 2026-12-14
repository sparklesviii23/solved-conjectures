# Gordon: broad early thinning with sublinear broken signs

Joint work of 01 and 03. This is an auxiliary game theorem, not a solution to Isbell's question. Notation is as in dec14-gordon-half03.md. The weighted-pressure and positive-dual lemmas are in dec14-gordon-dyn03.md §§1–3,5 and dec14-gordon-cap03.md. The trigonometric test and broad-gradient calculation are in dec14-gordon-half03.md §2 and dec14-gordon-strong03.md §2. This note specifies their composition; no unstated random independence of the adversary is used.

## A. Statement

Let G be cyclic of prime order p, and use negatives of visited positions. T consists of the spent increments together with 0, V of the visited negatives, D and Y their respective complements. Put t=|T|=|V|, F=D∩(−D), S=D∖F. A legal turn from a negative position x consumes a∈D and moves to y=x−a∈Y. Either player, called B, may implement the specified responses against an arbitrary other player W. Unless B starts, a round is a W move followed by a B move. If B starts, its one initial move is taken separately.

For 0<u<1/2 and 0≤a≤1 put
\[
  H_a(x)=\tfrac12+\tfrac{1-2x}{6}
          +(a-\tfrac23)(1-2x)^{1/4}.
\]
Fix ε>0. There is a ρ>0 depending on u,ε only with the following property: for every s>0 and all sufficiently large primes p, and any prelisted family of ≤exp(ρp) subsets A of G of size ≤ap, B can force both of the following:
* |S|≤sp throughout the first up+O(1) moves;
* simultaneously for every listed A, at t=up+O(1) one has
  \[
       |Y\cap A|/p\le H_a(u)+\epsilon. \tag{A}
  \]

Rounding t to the boundary of a full round is immaterial. A bounded change of endpoints does not affect the statement after running it with slightly smaller ε,s. The important order of parameters is ρ **before** s. No bound on p independent of s is asserted.

All measures and integrals below are normalized by p. A bounded phase partition means a partition by a bounded number of nonzero modular frequencies and dyadic phase bins of bounded resolution. The bounds are independent of p but need not be practical. For any fixed such bounds there are polynomially many possible partitions, cells, and cell unions. Their indicators admit uniformly bounded trigonometric approximations with arbitrarily small L¹ or L² error and bounded Fourier ℓ¹ norm: approximate interval indicators via Fejér convolution, then multiply for cells and add for unions. Primality implies that each nonzero phase is uniformly distributed on the p-grid.

## B. Policy

Use L successive blocks of almost equal numbers of complete rounds to t=up+O(1), with L a large fixed integer. Each has length at most βp B draws, β=1/L. The parameters in this section are finite constants. The approximation errors below may be made arbitrarily small. Write c=(1−2u)/4. In every block use the weighted sign controller (dyn03 §§1–3). Give block L a sign target ≤min(s/4,c/8); each previous block has target ≤1/200 of the next. Its initial S is allowed as in strong03 §1. Stop at the first failure. Before stopping the raw number of fresh options is ≥p−2t−|S|≥cp. The small targets can be decreased further at will. The separate opening, if any, leaves at most one ticket.

For each block j write Y₀ for the board at its start, m=1_{Y₀}. Use the cap multiplier φ_i=mχ(W_i) from cap03 with constants M,Λ=Mβ,K,α,ζ there. Here W_i denotes the clipped dual variable, not the player. Take M≥100/c, later large; K large; 0<α<1/4, ζ>0 small. At every turn, actual weights are φ_i times the then-current available-board indicator. In particular level-zero draws use the fresh board with these weights, subject to the next paragraph. At most 4/(M(1−α)²) of the ambient mass of the initial board is affected by the multiplier at any time, by cap03 (7). The clock and continuity bounds for this rule given in cap03 are independent of its final spectral tolerances b,σ.

Use the broad-gradient control of strong03 §2 in each block, with reference probability μ_i on destinations equal to the distribution proportional to the above weights on all legal fresh candidates at the latest level-zero round. Hold this probability until the next level-zero round. Such a reference exists because the initial draw of each block is a scheduled reset and it is at most R rounds old for the fixed reset period R of the block. The following bound can be required for every [0,1]-valued function g constant on any partition up to a prescribed complexity bound P₀,j:
\[
 \left|p^{-1}\sum_{i\in j}\left(g(y_i)-\langle g,\mu_i\rangle\right)\right|
   \le \zeta\beta . \tag{B}
\]
Here y_i is the B destination. Indeed μ_i has point masses ≤2/(cp), and the cumulative discrepancy vector has pointwise magnitude ≤1+2/c. The thresholded Fourier energy gradient from strong03 §2 works without change of principle, taking the same tolerance ψ=b_0²/100 for desired Fourier error b_0 and replacing the absolute 2 bound on the discrepancy vector there by 1+2/c. The number and mesh of marked frequencies and the uniform bound on the gradient just change by fixed factors. In particular every level-zero draw restricts to a union of extra phase cells of gradient ≤its μ_i-mean plus 2ψ. The included mass fraction is ≥ψ/(2‖gradient‖∞+ψ) by averaging, since the cells include every candidate at most its mean plus ψ. Positive levels preserve the marked phases and thus keep the gradient within ψ of its value at the start of the run, up to o(1) change of the gradient function. The energy argument gives the desired Fourier bound, which implies (B) by Fejér approximation. The number of possible mask cells and unions **used in a single realized block** is bounded, since the marked frequency lists only increase a bounded number of times.

Take b₀ before specifying any nonzero menu thresholds of this block. In particular the extra phase bounds and the lower bound on actual level-zero mass κ₀p are then fixed. The weighted sign controller gives a smallest menu mass κp and bounds on the number of mask types in the block. These can depend on the small sign targets and the input bound P₀,j. They are fixed before b,σ in the cap construction.

## C. Conditional transfer, simultaneous for the prelisted tests

Fix a block and a listed A, put f=1_A. For any small constant h>0, divide the block into boundedly many consecutive windows I in which the normalized clock lengths are at most h, using the clock in cap03 plus ordinary time. This can be done retrospectively. The number is bounded in terms of h before b,σ. Write Y_I,φ_I for the available set and multiplier immediately before the first B response of I. In each window
\[
 |Y^{(i)}\triangle Y_I|/p\le 2h+o(1),\qquad
 \|\phi_i-\phi_I\|_1\le\omega(h)+o(1)
\]
where the known modulus tends to zero, independently of b,σ.

For any fixed bounded phase partition P, there is a bounded refinement Q≥P such that on its cells C the averages
\[
  w_I(C)=\frac{\int_C1_{Y_I}\phi_I f}{\int_C1_{Y_I}\phi_I}
\]
(zero for empty denominator) have all the residuals
\[
    r_I=1_{Y_I}\phi_I(f-w_I)
\]
Fourier-small to any prescribed tolerance. As in strong03 §5, project in each measure 1_{Y_I}φ_I. If a residual has a large coefficient, adding the corresponding phase on a fine mesh raises its projection energy by a fixed amount; other energies cannot decline and total energy is bounded by the number of windows. Thus the complexity bound on Q depends only on P's bound, the window count and the tolerance, not on b,σ or the actual realization.

On every successful play except an event of probability o(1), simultaneously for all listed A,
\[
 p^{-1}\sum_{j=1}^L
  \left|\sum_{i\in j} \big(f(y_i)-w_I(C_Q(y_i))\big)\right|\le \eta. \tag{C}
\]
Here η>0 is an arbitrary small *total* accuracy to be chosen before s. In each window its own w_I and in each block its own Q are used.

To verify (C), the actual menu law for y is proportional to
\[
 1_{Y^{(i)}}(y)\phi_i(y)1_{L_i}(y)
                   1_{B^{(i)}\cap C_i}(x_i-y).
\]
The current W destination is x_i, B^{(i)} is either the fresh set immediately after W or the pre-W active set for a W+ service. Each unmasked set changes by at most four points per round; only one of the two is used. C_i is a level phase cell or the whole group, L_i a level-zero gradient union or the whole group. The just-created ticket cannot be spent immediately as it would return to a visited vertex. There are boundedly many mask types along the play, and all masses are ≥κp. Freeze the two unmasked sets, Y and φ within each window at its start. In the numerator for f−w_I this costs at most (6h+ω(h)+o(1))p per round. For each pair of masks, each pool type and each window, the sum of absolute values of the frozen numerators is bounded by
\[
 \|\widehat{r_I1_{L_i}}\|_\infty p^2 .
\]
Indeed put the signs of the individual sums on the distinct x_i and apply Cauchy–Schwarz and Parseval to the resulting bilinear convolution. The displayed Fourier norm can be made arbitrarily small by the Q construction since the L_i have bounded-complexity Fejér approximations and |r_I|≤1. First choose h then the Q tolerance so the sum of absolute conditional-mean errors, in units of p and divided by actual menu masses in each round, is ≤η/(4L) for each block. The required Q complexity is now known **before** b,σ.

Finally pass to actual samples. For a fixed A and every deterministic list of block signs, window intervals, bounded phase partitions Q and [0,1]-valued step functions with values rounded on a fixed mesh ≤η/32, the centered sum of the signed sample errors against the true current menu law is a martingale with differences bounded by 2. One applies this up to any stopping point. Its probability of exceeding ηp/2 in absolute value is at most 2exp(−η²p/32) for at most p draws. There are polynomially many lists for every fixed choice of all complexities, even for the retrospective intervals and partitions; the number of blocks and windows and of quantization levels is fixed independently of p. Thus ρ=η²/100 suffices **independently of all sign thresholds**. On this simultaneous event take the realized partitions, weights approximated by the grid, and block signs of the actual deviations. Rounding costs ≤ηp/16. This proves (C), with slack. No martingale statement for a future-selected arbitrary subset of A is used.

## D. Removing the weighted filters by two nested projections

This is the purpose of the capped dual. The parameters and verification are included because the controller menus may be very small and a census losing an inverse menu fraction is not sufficient.

Let Y_end be the available board after the block's last B reply. Put
\[
 f_j^*=1_{A\cap Y_{\rm end}},\qquad
   g_P=E_m(f_j^*|P),\quad g_Q=E_m(f_j^*|Q),
\]
where E_m uses measure m, not its restriction to the window. Use 0 on all null cells. Crucially **the test f in (C) remains the original indicator of A**. The starred set is used only for a deterministic lower bound on the numerator.

Take the trivial partition as P for block one. In each later block take P to be the preceding final refinement Q⁺ described below. The a priori bound on P is the input P₀,j used in (B). In each block, after fixing the Q complexity bound in (C), specify the cap's b,σ to give cap03 (1)–(2) for Q. Now take Q⁺≥Q fine enough to approximate every φ_I on Y₀ by Q⁺-cell constants to sup error ≤τ, where τ>0 is chosen small. This uses a bounded further number of phases: every dual optimizer has bounded Fourier support and L² norm after b,σ by cap03 §2, so its Fourier series varies little on a sufficiently fine phase partition, as do the clipped slope and piecewise linear cutoff. It is enough to approximate on Y₀ only. There are boundedly many windows. Thus the Q⁺ complexity bound is finite and available for the next block. No occupancy at the Q⁺ resolution is assumed.

Write \(g_+=E_m(f_j^*|Q^+)\) and \(D_j=\|g_+-g_P\|_{L^2(m)}^2\). Then
\[
                    \sum_j D_j\le 3. \tag{D}
\]
Indeed D_j is the projection energy increase. On a fixed partition the energy is the sum of squared numerators divided by cell masses. Between successive blocks denominators only decrease. Decreasing a numerator by d lowers the energy term by at most 2d when the old denominator is retained, and the smaller denominator cannot lower it further. Empty denominators have zero numerator. The changes of numerators are the removals from the nested starred sets and have total mass at most one. The final energy is at most one. This proves (D) by telescoping.

On each Q-cell C of positive m-mass let
\[
 d_C=\frac{\int_C m|g_+-g_Q|}{\int_Cm},\qquad
 r_C=|g_Q(C)-g_P(C)|.
\]
For each of d,r the integral against m is at most \(\sqrt{D_j}\) by orthogonality and Cauchy–Schwarz. If \(\int_C\phi_I>\theta\int_Cm\), then
\[
                     w_I(C)\ge g_P(C)-r_C-\frac{d_C+2\tau}{\theta}. \tag{E}
\]
Indeed the numerator defining w_I includes \(\int_C \phi_I f_j^*\); its denominator is at most \(\int_C\phi_I\). For the latter weighted ratio first replace φ_I by a Q⁺-step function in [0,1] in the numerator and in the corresponding multiple of the denominator, at cost ≤2τ times m(C). The starred indicator projects exactly to g_+ there, and replacing g_+ by g_Q costs at most d_C times m(C). If the actual denominator is zero, the starred numerator is zero too, so the same lower bound applies.

For visits with \(\int_C\phi_I\le\theta\int_Cm\), use the **first such window start** for each C. By (1) of cap03, prior n_i(C) is already at least \((1-\alpha)(1-\theta)\Lambda\int_Cm-e_C\). The final count is at most \(\Lambda\int_Cm+\int_C H+e_C\), with \(\int H\le 2\beta/K\), \(\sum e_C\le\zeta\beta\). Since the total prior counts over those disjoint cells are ≤β, the fraction of all possible low-weight visits, including each first qualifying draw, is bounded by
\[
         \beta\,\frac{\alpha+\theta+2/K+2\zeta}{1-\alpha-\theta}. \tag{F}
\]
This applies even if a later window has larger weights; there is no sum over windows in (F).

On the other visits charge r_C and d_C by (2) of cap03, giving each cost ≤\(M\beta\sqrt{D_j}+(2/K+\zeta)\beta\) in units of p. Summing (E), (F), (D) and using β=1/L, the aggregate lower-bound error when replacing w_I by g_P in (C) is ≤
\[
    \frac{\alpha+\theta+2/K+2\zeta}{1-\alpha-\theta}
   +(1+\theta^{-1})\big(M\sqrt{3/L}+2/K+\zeta\big)+2\tau/\theta.
   \tag{G}
\]
All uses of Q⁺ were inside integrals. This is what lets the projected masses be controlled after seeing the menu thresholds without any recursive dependence of those thresholds on the final filter frequencies.

## E. Broad comparison, recursion and constants

Write \(x_j=t_{\rm start}/p,\ v_j=|A\cap Y_0|/p\) for a block, and \(b_j\) for its number of B draws divided by p. Thus the next x is \(x_j+2b_j\). In a level-zero reference, normalized eligible mass is at least \(1-2x_j-d\) where one may take
\[
  d=4\beta+\sup |S|/p+\frac{4}{M(1-\alpha)^2}+o(1).
\]
This follows by removing from Y₀ the later visited labels, the exclusions from nonfresh colors, and the lost filter mass. On m the integral of g_P is exactly \(|A\cap Y_{\rm end}|/p\), at least \(v_j-2\beta\). For a [0,1]-valued score of total integral v on m, the mean on any weighted submeasure of m of mass w is at least \(1-(\int m-v)/w\). Consequently every such reference and all of its uses within the block give
\[
 \langle g_P,\mu_i\rangle
  \ge \frac{v_j-x_j}{1-2x_j}-O_u(d+\beta). \tag{H}
\]
Here \(d<(1-2u)/2\) is ensured below; the displayed expression follows directly by inserting \(\int m=1-x_j\) and the lower bounds for w,v. This argument uses no independence of the W destinations.

Every actual B hit of A is a distinct removal from \(A\cap Y_0\). Combining (C),(E)–(H),(B) yields
\[
 v_{j+1}\le v_j-
        b_j\frac{v_j-x_j}{1-2x_j}+\epsilon_j,\qquad
 \sum_j\epsilon_j\le
    \eta+\zeta+\text{right hand side of (G)}+O_u(d+\beta).
\]
All ε_j can be taken nonnegative. The function H_a in (A) satisfies \(H_a(0)=a\) and
\(H_a'=-(H_a-x)/(2(1-2x))\). Its second derivative is bounded on the fixed interval. Subtract its Taylor expansion at each block start. The coefficient of the prior difference is \(1-b_j/(1-2x_j)\in[0,1]\) for L large. Thus the excess over \(H_a(u)\) is at most \(\sum_j\epsilon_j+O_u(\beta)+o(1)\), using the O(1) possible initial labels.

For clarity the choices are noncircular. With u,ε given first take η small, setting ρ=η²/100. Then choose α,θ small, K large and ζ,τ small to bound their terms in (G). Choose M large relative to c and the desired error in (H); then take L large so all β and \(M/\sqrt L\) terms are small. Given s choose the sign targets even smaller if needed, making the term \(\sup |S|/p\) negligible. In each block in chronological order:
1. use the preceding Q⁺ complexity bound for P, choose (B)'s accuracy and gradient mesh;
2. with cap modulus already fixed and independent of b,σ, set all weighted sign-controller thresholds;
3. set window and Q bounds for (C);
4. choose b,σ for the Q estimates of the cap and then the Q⁺ bound.

The constructed policies in fact need only these *bounds*, not the partitions P,Q,Q⁺ selected retrospectively. The constants, including numbers of windows, may grow very rapidly but are independent of p. Taking p sufficiently large makes the finite-block failure probabilities of sign control and (C) jointly less than one against every opposing strategy. Finite perfect-information determinacy gives a deterministic strategy satisfying both objectives. This proves (A).
