# two genuine mass aliases for the shared-blur finite jets

Keep the relative-gain shared-blur finite-jet model of [the finite-jet derivation](relative-gain-shared-blur.md). Its univariate equation has at most three positive-ratio roots, and at least two distinct masses can genuinely produce identical finite data under smooth compact aperture and blur laws. This is not a full-spectrum alias.

## An improved algebraic ceiling

For pressure gap L=c_+−c_- write t=(s−c_-)/(c_+−s)>0. Let e_-=f>0, e_+=g>0, h=L_- d_- and k=L_+ d_+. Multiplying H(s)=0 from [the finite-jet derivation](relative-gain-shared-blur.md) by L^4 t^4/(1+t)^2 gives
        (1+t)^2(f−g t^4) − L²(h t² + k t^4) = 0.
The nonzero coefficients have the sign structure
        positive, positive, arbitrary, arbitrary, negative, negative,
because the cubic coefficient vanishes. There are at most three sign changes regardless of h and k. Descartes's rule bounds the positive roots, counting multiplicity, by three. Guard constraints can remove further roots.

## Exact two-world example

Use pressures 0 and 1, masses s_0=1/2 and s_1=13/25, relative gain coefficients both one, and common science gain G_0=1 in world zero. Define
        u_-(s)=s², u_+(s)=(1−s)²,
        v_-^0=1/20, v_+^0=1/25, Δ=v_-^0−v_+^0=1/100,
        d_j=v_j^0 u_j(s_0),  a_j=d_j/u_j(s_1),
        G_1=(a_-−a_+)/Δ,  v_j^1=a_j/G_1,
        k_j=(u_j(s_0)/u_j(s_1))²/G_1.
Here G_1>0, v_j^1>0 and k_->1. Write W_j=(4/3)μ4_j+4v_j² for the fourth intensity factor in e_j=G u_j² W_j, where μ4 is centered fourth moment. Set W_+^0=1/25, and
        W_-^0 = [8(v_-^1²−v_+^1²−v_-^0²+v_+^0²)+(k_+−1)W_+^0]/(k_-−1).
Set W_j^1=k_j W_j^0 and μ4_j^q=(3/4)(W_j^q−4(v_j^q)²). Exact arithmetic gives strict interior bounds (v_j^q)²<μ4_j^q<v_j^q for all four pairs. By construction both science first and second jets match, with equal R_j(0) if positive additive offsets are adjusted (e.g. select B_j^q=2−G_q). Also Δ and K=κ4_-−κ4_+ are identical in both worlds, since κ4=μ4−3v²=(3/4)(W−8v²).

Each of these four moment pairs is realized by a smooth even probability supported in [-1,1]. For 0<v²<μ4<v, the elementary symmetric atom law has total mass v²/μ4 at ±√(μ4/v) split equally, and the rest at zero. To smooth while keeping the moments exact, convolve with an even sufficiently narrow smooth probability bump of variance b2 and fourth moment b4, but first set the atomic target to v−b2, μ4−6(v−b2)b2−b4. The strict inequalities persist, and with small enough smoothing support remains strictly inside [-1,1].

One can even match the separately observed monitor moments through order four, rather than only their pressure differences. Let f_j^q be the smooth science laws just made. In world zero use common independent blur f_-^1*η at both pressures; in world one use common independent blur f_-^0*η at both, with η any fixed even smooth bounded-support density. The minus monitor laws are fully identical by commutativity; the plus laws have the same second and fourth cumulants because their contrasts with minus were already matched. Evenness also equates first and third moments. Thus the finite selected data are indistinguishable, despite the distinct interior mass values. This does not claim equality of whole science or plus monitor spectra, or a hardware demonstration. The exact sharp ceiling of physical roots versus algebraic roots remains open above two.

