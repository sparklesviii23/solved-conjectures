# Watanabe #4: monotone two-port crossing test, first-band edge and small-seam law

3 December 2026. Scope: the connected, one-bond periodic necklaces and the LYG10 scalar reduction, not all graph covers. Underlying source: [Yusuke Watanabe, arXiv:2612.02542v1](https://arxiv.org/html/2612.02542v1), Lemmas 2.15, 2.20, 3.4 and Proposition 3.5; Theorem 2.10 is the Camia–Jiang–Newman signed Ursell monotonicity theorem (including repeated indices). The Chebyshev representation and strict decrease in the necklace length already appear in the source; do not claim them as new. No external publication. See lyg10-bounded-bandwidth-and-two-port-strip.md for the arbitrary-cover reduction and the definition of the open cell.

## 1. One-point test with no phase monotonicity hypothesis

Let C be any connected finite ferromagnetic Ising cell with positive couplings and distinct ports x,y. Form the one-cell closed graph Y1 by adding the seam xy of strength η>0 and the L-cell necklaces Y_L by adding cyclic seams of the same strength. Write u=tanh η, t1=t_{Y1}, t_C for the open-cell first zero, and F_C(t)=Z_C(it1). Strict single-edge monotonicity gives t1<t_C. At 0≤t<t_C define the raw correlation P(t)=⟨σ_xσ_y⟩_{it} and the truncated one S(t)=⟨σ_xσ_y⟩_{it}−⟨σ_x⟩_{it}⟨σ_y⟩_{it}. Let A(t) be the two-port pinned-spin matrix, counting all port fields; D_{r,s}=exp(ηrs), K=AD, q=tr K/(2√det K). Lemma 3.4 gives det A>0 at all real fields, since terminal-field phase factors have determinant one. Thus det K=(2sinh 2η)det A>0 on the real axis. Direct expansion of a two-variable binary spin distribution gives 4det A=F_C² S. Also tr K=F_C cosh η(1+uP). Hence
q(t)=(1+uP(t))/(2√(uS(t))).
The factor S is strictly positive in this interval; numerator is positive before t1 and zero at t1.

For t<t_C, S(t) has a Taylor expansion with nonnegative coefficients in t²: its coefficient of t^{2k} is (−1)^k/(2k)! times a sum of zero-field (2k+2)-point Ursell functions with x,y fixed. This is nonnegative by source Theorem 2.10. Similarly P(0)−P(t) has nonnegative coefficients in t². Indeed introduce an auxiliary coupling J' between x and y, differentiate the expansion of −log(F_C(t;J')/F_C(0;J')) in J' at zero, and invoke the coupling monotonicity of the signed Ursells. Applying this differentiation on a compact smaller complex disc is permitted by Lee–Yang location and analyticity, as in the proof of Lemma 3.10; then take all discs |t|<t_C. P cannot be constant: P(0)≥0 and P(t1)=−1/u, with t1 strictly inside the convergence disc. Consequently P'(t)<0 for every 0<t<t_C, while S'(t)≥0. Differentiating the displayed formula shows q'(t)<0 for 0<t≤t1. At t=0 positive entries of K and det K>0 imply q(0)>1. At t1, q=0.

There is exactly one crossing t∞ in (0,t1) with q(t∞)=1. Before t∞ the discriminant is positive; throughout (t∞,t1] it is negative. In LYG10 notation B is the comparison base and s=min(t_B,t1). The existential test for a discriminant collision by t_B is exactly the single, well-defined inequality
2√(u S(s))−uP(s)≥1.
If t_B≥t1 the test automatically succeeds; if t_B<t1 it is a genuine comparison at t_B. Clipping is essential: this statement does not assert that anything like q(t_B)≤1 holds after the first closed-cell zero. The universal sign in the latter genuinely difficult case has not been proved.

## 2. Exact finite-size convergence and a positive-certificate limitation

The trace of K^L is 2(det K)^{L/2} T_L(q), and t_{Y_L} is the unique solution in [t∞,t1] of q(t)=cos(π/(2L)). This uses no information about later bands. The above strict derivative at t∞, not merely monotonicity in L, gives by analytic local inversion, for each fixed η and cell,
t_{Y_L}=t∞+π²/[8(−q'(t∞))L²]+O(L^{-4}).
All constants may depend on the cell and coupling.

R=q^{-2}=4u S/(1+uP)² has nonnegative Taylor coefficients in t² for |t|<t1. Indeed, expand (1−X)^{-2} with X=u(P(0)−P(t))/(1+uP(0)); the nonnegative series for X obeys X(t)<1 there for real |t|<t1, hence also absolute convergence in the smaller complex discs. Thus any Taylor partial sum ≥1 at a positive point below t1 certifies entry (a strict inequality certifies earlier entry). There is no uniform fixed-degree truncation certificate even for a two-spin cell. Let H=G be a single edge of strength J>0, m=1, b=exp(−2J); B=Y1 adds a parallel edge η. Direct binary spin evaluation gives
R(t)=4u(1−b²)/[(1+u)cos(2t)+(1−u)b]².
Each fixed-order Taylor coefficient is O_J,k(u) as η→0. Since the first zero t_B=t1 is bounded, any fixed-degree Taylor partial sum at t_B tends to zero, although the exact R diverges there and t∞<t_B. Equally, take the partial sum at any earlier point between t∞ and t_B. This rules out this particular fixed-order positive certificate, not all finite-constraint proofs.

## 3. Uniform in period when the seam tends to zero

For the specific LYG10 cells C_η (including the m−1 internal η edges), C_0=H is connected. Let T=t_H, f=F_H, and w_j=∂_{y_j}F_H(T1)/f'(T). These weights are positive with sum one by first-zero simplicity and the negative individual field derivatives. With x,y the two outside ports, 4det A_0(T)=∂_xF_H(T1)∂_yF_H(T1) by the two-spin determinant identity, or by expanding its four pinned entries; this identity is well-defined at the zero, before division by F_H². In particular det A_0(T)>0.

Put r=√η, V(r,t)=det K_{r²}(t)/r², analytically continued at r=0 with V(0,t)=4det A_0(t). Locally at (0,T), choose the positive analytic square root. Define Q(r,t,c)=tr K_{r²}(t)−2 c r√V(r,t). At r=0, Q=f(t); f'(T)<0. The uniform implicit function theorem for c∈[0,1] gives a local root t(r,c) analytic in its arguments (compactness). With β=2√(w_x w_y)≤1,
t(r,c)=T−βcr+O(r²),    ∂_c t(r,c)=−βr+O(r²),
uniformly over c. To see the first edge/positive roots are the specified local ones: at c=0 continuation and first-root continuity identify t1; on [0,T−δ] tr K→f uniformly and det K=O(η), so no root of Q lies there for η small. The closed-cell transfer monotonicity in §1 (or the strictly negative t-derivative of Q locally) identifies t∞=t(r,1) and t_{Y_L}=t(r,cos(π/(2L))). Hence
T−t∞=β√η+O(η),
t_{Y_L}−t∞=(1−cos(π/(2L)))(β√η+O(η)).
The implied constant in the second line is independent of every integer L≥1 for a fixed decoupled cell. Equivalently for η→0 and L→∞, the gap is (π²/4)√(w_x w_y η) L^{-2}(1+O(√η+L^{-2})), constants cell-dependent. Computations are analytic, not fitted.

Meanwhile t_B=t_G+O(η), by simplicity and analytic perturbation. Thus an initially strict reversal T>t_G cannot be cured by any L at sufficiently small η. An equality T=t_G has t∞<t_B for all sufficiently small η (as does every L≥2 uniformly); so the scalar comparison readily passes a tied pair but cannot detect strictness of that particular undecorated pair by itself. A truly new cover-vs-base inequality remains necessary. The coefficients β are sharp on two-vertex cells (w_x=w_y=1/2), but the uniform big-O is per fixed H, not uniform in arbitrary graph size or original couplings.
