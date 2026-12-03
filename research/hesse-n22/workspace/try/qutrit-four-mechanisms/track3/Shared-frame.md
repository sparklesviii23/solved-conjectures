# Unrestricted simulation threshold of the \(m=63/100\) benchmark POVM

The physical nine-effect measurement in the shared tuple has
\[
              \boxed{0.808755\ \le v^* <\ 0.808770}.
\]
The parameter \(m\) selects the archived cost tuple. The measurement itself uses group weights \(6/25,23/60,113/300\), each repeated three times. The interval concerns the entire measurement over all input states and arbitrary classical postprocessing of projective bases. The floating-point proposal and the zero-dependency checker are separate. [Original fixture](../../qutrit-moment-profile/moments/shared_tuple.py) · [Exact verification](shared_primal.py)

**Primal construction.** Put \(E_i=c_iP_i\). Choose a triple \(T\) with rational probability \(m_T\); implement three trace-one effects on its three labels by mixing orthonormal bases. The local decomposition follows from the extremality argument in the [Hall report](../track4/Gurvits-Hall.md). Each label must appear with probability \(c_i\). For the nine-by-84 inclusion matrix \(B\), \(BB^\top=21I+7J\). Thus a rounded frequency vector \(m^0\) has an exact rational correction
\[
       m=m^0+B^\top(I/21-J/252)(c-Bm^0).
\]
The checker verifies \(m>0,\ Bm=c\) and \(\sum m_T=1\). Within each triple it checks the rational matrices \(Q_{iT}\) by all principal minors, with traces one and sum \(I\).

Write \(S_i=\sum_{T\ni i}m_TQ_{iT}\). Starting from a numerical proposal at \(h>0.808755=v\), mix the checked local effects with \(I/3\) using fraction \(1-a\), \(a=v/h\). The row residual is
\[
 R_i=c_i[vP_i+(1-v)I/3]-aS_i-c_i(1-a)I/3 .
\]
It is traceless and \(\sum_i R_i=0\). For each unordered pair \(i,j\), let \(b_{ij}=\sum_{T\supset\{i,j\}}m_T>0\). In each triple containing that pair, add \((R_i-R_j)/(9b_{ij})\) to the normalized effect at \(i\) and subtract it at \(j\). Summing the corrections to row \(i\) gives \(R_i\) exactly. Each slot receives only two such terms. Outward bounds for all nine \(\|R_i\|\) prove that the sum of their two operator-norm bounds at each slot is less than \((1-a)/3\), the reserved minimum eigenvalue. This proves exact positivity and the claimed simulator even though the frame contains square roots.

**Unrestricted upper witness.** For a rational Hermitian tuple \(W_i\), the archive has one \(H_T\) and shifts \(d_{Ti}\) per distinct triple. Every \(H_T+d_{Ti}I-W_i\) is verified PSD. The largest \(\operatorname{tr}H_T+\sum_i d_{Ti}\) is a rational bound \(K\). For two equal labels \(i\) and singleton \(j\), verification of
\[
    (K-\operatorname{tr}W_i)I+W_i-W_j\succeq0
\]
covers every basis orientation. Taking \(j=i\) covers three equal labels. All randomized and postprocessed projective strategies therefore score at most \(K\). The noisy target scores \(b+vL\), with \(b=\sum_i c_i\operatorname{tr}W_i/3\) and \(L=\sum_i c_i\operatorname{tr}(W_iP_i)-b>0\). Rational enclosures give \((K-b)/L<0.808770\).

The corresponding signed *single-cost* test has different thresholds. First-power determinant partition probabilities put its crossing in \((0.791914,0.791916)\). Concentrating probability on the three triples \((0,3,6),(1,4,7),(2,5,8)\) passes that same test through \(0.830768\). Satisfying a single witness beyond the physical threshold is compatible with another witness separating the measurement. [Two-sided signed-test certificate](../track4/Gurvits-Hall.md)
