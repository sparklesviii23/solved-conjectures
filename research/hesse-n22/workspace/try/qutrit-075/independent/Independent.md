# Planted qubit and trace-ratio pair tests

For up to nine complex contacts the exact replay certifies these closed normalized-minimum bands.

| Visibility | Normalized minimum trace (m) | Interpolation cells | Exact pair-vertex checks |
| --- | --- | ---: | ---: |
| 283/400 | [41/100, 111/250] | 70 | 516,903 |
| 283/400 | [443/1000, 123/250] | 68 | 296,764 |
| 177/250 | [41/100, 9/20] | 88 | 767,209 |
| 177/250 | [9/20, 12/25] | 86 | 339,101 |

Run `python3 -IS verify_independent.pyz` using the archive's full path from any directory. [Exact profile replay](verify_independent.pyz)

Use the contact normalization and notation of the [conditional pair proof](../../free-mass-cover/recovery/conditional-pair/Conditional-pair.md). Let \(u=\sqrt{1-x}\), \(y=a_{ij}/s_i\), \(z=a_{ji}/s_j\), and \(\alpha=(1-v)/3\). Each test is a lower bound on the surplus of genuine labeled bases. Consequently its nonnegative multiple can be added under the hypothesis of simultaneous failure.

## Planting a ray and relabeling projected outcomes

Fix label \(i\), plant the column \(P_i\), and compress the tight contact frame to \(Q_i=I-P_i\). The operators \(3p_jQ_iP_jQ_i\) sum to \(Q_i\). Simulate this qubit POVM at \(w=81649/100000<\sqrt{2/3}\) on the complementary plane, and let \(\beta=(1-w)/2\). The standard disk proof of the qubit result uses Bloch-space balls whose center separations are bounded by the sum of their radii. At the smallest enlargement making them intersect, at most four active radial directions have zero in their convex hull. A pair of active directions has dot product at most \(-1/3\), so the separation bound forces the enlargement to be at most \(\sqrt{3/2}\). This gives a common Helstrom majorant for the witness after scaling its Bloch centers by \(w\), proving projective simulability by separation. Zero radii follow by a limit.

Reporting each proposed outcome \(j\) gives surplus
\[
\alpha s_i+3\sum_jp_j\{(\alpha-\beta)(1-x)s_j+
       [\beta-(1-\beta)x]a_{ji}\}.
\]
Here \(\operatorname{tr}(A_jQ_iP_jQ_i)=x a_{ji}\) and \(\operatorname{tr}(A_jQ_i)=s_j-a_{ji}\). Before reporting outcome \(j\), we may instead assign that effect to the pivot label \(i\), because only its classical label changes. The gain is the positive part of
\[
(\alpha-\beta)(1-x)(s_i-s_j)-w s_i y+[(1-\beta)x-\beta]s_j z.
\]
Replace the trace difference by \(s_{i,l}-s_{j,h}\) if \(\alpha\ge\beta\) and by \(s_{i,h}-s_{j,l}\) otherwise. Replace the second trace by \(s_{i,h}\), and the last bracket by its value at the left endpoint of the current \(x\)-interval. Use \(s_{j,l}\) or \(s_{j,h}\) in the last product according as that endpoint coefficient is nonnegative or negative. This supplies a uniform affine-in-\((x,y,z)\) lower bound over the pair cell. Its positive part and its transposed counterpart split the polygon into four domains. Interpolation of the nonnegative planted multipliers is valid because each incident corner uses a uniform lower bound on the same physical switch gain.

## Binary pinching and retaining the normal credit

Put \(S=a_{ij}+a_{ji}\), \(D=a_{ij}-a_{ji}\), \(\Delta=s_i-s_j\), \(k=1-\alpha\), and \(h=|\Delta|/(s_i+s_j)\). Binary failure implies
\[
 \sqrt{u^2S^2+xD^2}+|ku^2\Delta-D|\le vu^2(s_i+s_j).
\]
The two-ray plane contributes at least its compressed eigenvalue difference to the trace norm, and the orthogonal line contributes the absolute value displayed. Using \(\sqrt{u^2S^2+xD^2}\ge uS\) yields the two oriented inequalities
\[
 (1+u)y-(1-u)r z\le u^2[v+k+(v-k)r],\qquad r=s_j/s_i,
\]
and the transposed bound. For a fixed overlap cell, decrease \(u\) to its rational lower endpoint, increase \(r\) on the left, and decrease \(r\) on the right, where \(v-k<0\). These are affine sides in the pair polygons.

Also the radical on the left is 1-Lipschitz in \(D\). Replacing \(D\) by \(ku^2\Delta\) gives
\[
 S/(s_i+s_j)\le u\sqrt{v^2-x k^2h^2}.
\]
If \(h_0\) is a lower bound for \(h\) on the trace halo and \(L\) is the left overlap endpoint, the right side is at most \(u q\) with \(q=v-L k^2 h_0^2/(2v)\). Combining with \(y,z\le1-x\) gives
\[
 y+z\le(1+r_0)u q+(1-r_0)(1-x),
\]
where \(r_0\le\min(s_i/s_j,s_j/s_i)\). If \(u q\ge1-x\) the individual caps suffice. Replace \(u\) by each of four rational upper tangents for affine polygon faces.

For the retained normal term let \(b\) be a least-trace label, \(m=s_b\), and let \(\lambda_i\ge0\) weight the conditional pair surplus of pivot \(i\). Binary failure gives \(a_{bi}\le C_i=(1-2\alpha)m_h-\alpha s_i\), including the diagonal where \(a_{bb}=0\) and \(C_b\ge0\). For \(\eta\ge0\) and a nonnegative row field \(\rho_i\ge\eta-\lambda_i\),
\[
\sum_i p_i\lambda_i a_{bi}/2
\ge \eta m_l/6-\sum_i p_i\rho_i C_i/2.
\]
This uses \(\sum_i p_i a_{bi}=m/3\) and checks \(\rho_i+\lambda_i\ge\eta\) at all interpolation corners. The row terms have the same bidegree as before.

## Rational upper bounds on the optimal pair-plane cost

For (0le tle1), Cauchy–Schwarz gives
[
 sqrt{u^2S^2+xD^2}ge usqrt{1-t^2x},S+t x|D|.
]
Thus the plane charge after multiplying by (1-x) is at most
[
 (1-u)S/2-	frac{x}{2}ig[t|D|-d_t(u)Sig],qquad
 d_t(u)=rac{t^2u}{1+sqrt{1-t^2+t^2u^2}}.
]
The discount (d_t) increases in (u). It is at most (t) and at most (b u) for any rational (b) with (t^2le2b-b^2). The checker takes the least of these bounds and an outward rational evaluation at the upper overlap-root endpoint. At fixed (t), a lower bound on the first orientation inside brackets is
[
 (t-d)s_{i,l}y-(t+d)s_{j,h}z,
]
where (d) is the computed upper bound on (d_t). The other orientation interchanges (i,j). The lower bound on the actual discount is the maximum of zero and these linear forms. Their sector boundaries depend only on (y/(y+z)) away from the origin. The checker intersects their sectors and the qubit-switch regions with the pair polygon, enumerates its affine vertex functions, then checks the resulting one-variable inequalities by the existing rational Bernstein replay.

## Exact check on an archived physical fixture

The [determinant-reweighting fixture](../../free-mass-cover/fixedframe/gram/Gram-ceiling.md) has normalized minimum trace in \((39735/100000,39736/100000)\) and every secondary eigenvalue fraction in \((11/100,17/100)\). At \(v=3/4\), the exact optimal two-ray plane and retained normal credit give conditional surplus greater than \(113/1000\) for the sixth pivot. The replay constructs the physical costs, checks contact normalization, and encloses each plane radical by an integer square root. Run `python3 -IS verify_fixture.pyz` using its full path from any directory. [Standalone fixture replay](verify_fixture.pyz)
