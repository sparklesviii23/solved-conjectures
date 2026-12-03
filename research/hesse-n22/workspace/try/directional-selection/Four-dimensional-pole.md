# Three cost rays suffice at visibility 2087/2500 in dimension four

Let the positive cost matrices be $A_i=s_i Q_i$, where $Q_i$ are rank-one projectors, $s_i>0$, and a POVM $E_i$ has $A_i E_i=0$. A labeled orthonormal basis $(x_j,i_j)$ passes at $u$ if
$$
 d\sum_j x_j^*A_{i_j}x_j\le (1-u)\sum_j s_{i_j}.
$$
A zero cost passes at one by using its label on every column. For the positive costs above there is always a passing basis at $u=2087/2500$. No hypothesis on the traces, contact ranks, or reality of the cost directions is needed.

## The cost of excluding three rays

Use a three-dimensional space containing any three selected unit cost vectors. Write $H$ for the least achievable sum of costs, assigning each of the three labels once whenever the minimum is positive. The three-state exclusion argument in [the qutrit proof](anisotropy/Pure-pole.md) yields
$$
 H\,\frac{1}{3}\sum_{i=1}^3 1/s_i
 \le \frac{1}{3}(h-m-l)_+^2 ,
$$
where $h\ge m\ge l\ge0$ are the singular values of the matrix with the three cost vectors as columns. Indeed, for positive minimum the dual proof there gives $\sqrt{MH}\le\sqrt p-\sqrt q-\sqrt r$, where $M=\sum_i(1/s_i)/3$ and $p,q,r$ are the diagonal of the average cost projector in a dual eigenbasis. Here $p\le h^2/3$, $q+r\ge(m^2+l^2)/3$ and each of $q,r$ is at least $l^2/3$. At fixed sum, the square-root sum is smallest at the most unequal allowed pair, giving $\sqrt q+\sqrt r\ge(m+l)/\sqrt3$. Dependent triples follow by perturbing the three slots and using compactness. In the zero-minimum case a perfectly excluding labeled basis exists, as shown in the same proof; it may repeat labels. The fourth axis is perpendicular to all three cost rays. Assign it to a greatest-trace label of the triple. Its cost vanishes and the sum of assigned traces is at least $4\sum_i s_i/3$ whenever the three slots are used once.

Write $G$ for the three-ray Gram matrix, $D=\det G$, $e=e_2(G)=\sum_{i<j}(1-\operatorname{tr}Q_iQ_j)$. By the harmonic-arithmetic mean inequality, failure of this selection requires $h-m-l>a_*:=\sqrt{3(1-u)}$. Put $b=hm+hl-ml$. Direct multiplication gives
$$
 2b=3-(h-m-l)^2,\qquad b^2=e+2(h-m-l)\sqrt D .
$$
In particular $e+2a_*\sqrt D<9u^2/4$ on failure. Also $h\ge1$, $h^2+m^2+l^2=3$, and
$$
 \sqrt D=hml\le\min\{h(h-a)^2/4,\ h(3-h^2)/2\},\qquad a=7039/10000<a_*.
$$
The first function increases and the second decreases for $1\le h\le\sqrt3$. At the rational cut $16089/10000$ both are below $k=331/1000$. Consequently all failed triples satisfy the simpler polynomial bound $e+(2a/k)D<9u^2/4$.

## Two restrictions imposed by physical contact

Choose the least-purity state $\rho$ in the convex hull of the $Q_i$, with $t=\operatorname{tr}\rho^2$. Projection onto this convex hull gives $\operatorname{tr}(Q_i\rho)\ge t$ for every label, with equality on the labels of a minimizing decomposition. The physical contact gives $t\le7/12$. To see this when $t>1/4$, set $T=(\rho-I/4)/\sqrt{t-1/4}$ and $p(z)=\det(zI-T)$. Resolve the kernel POVM into rays with projectors $P_j$ and weights $c_j$, preserving labels. The weighted sum of the characteristic polynomials of the compressions of $T$ to $P_j^\perp$ is $p'(z)$, by the cofactor identity and $\sum_j c_jP_j=I$. Above the largest root of $p'$ this sum is positive. Interlacing implies that at least one compression has maximum eigenvalue below $z$ (or at most $z$ by a limit at a degenerate level). It contains its associated cost ray. Hence $\sqrt{t-1/4}\le\max\operatorname{root}(p')$. The three derivative roots have sum zero and squared sum $1/2$ by coefficient comparison, so their largest is at most $1/\sqrt3$.

There is a second restriction when $t>1/2$:
$$
 e_3(\rho)\ \ge\ t(2t-1)^2 .
$$
Indeed $B=\rho-tI$ has exactly one positive eigenvalue and three negative ones. The top eigenvalue of $\rho$ can equal $t$ only for a state uniform on its support, which the stated range and $t\le7/12$ exclude. For each cost ray $\phi$, $\phi^*B\phi\ge0$ implies $B^{-1}|_{\phi^\perp}\preceq0$ in the sense of compression: apply the Cauchy inequality with signature $(+---)$ to $|B|^{1/2}\phi$ and every $|B|^{-1/2}x$ with $x\perp\phi$. Summing over the kernel POVM gives $\operatorname{tr}B^{-1}\le0$. Since $\det B<0$, $e_3(B)\ge0$. Expanding the shift using $e_2(\rho)=(1-t)/2$ gives the claim.

## Distinct triples

Draw independently from a minimum-purity decomposition $\rho=\sum p_iQ_i$. If $t=1/4$, the unconditional mean of $e$ is $3(1-t)=9/4>9u^2/4$. Otherwise the active hyperplane is proper and Carathéodory gives at most 15 rays. Pad to 15 by zero weights. In every positive-weight row, the mean pair separation $1-\operatorname{tr}Q_iQ_j$ equals $1-t$. A pair at separation at least $u^2$ passes regardless of traces: the two-dimensional eigenbasis of the difference of the projectors has equal assigned errors $(1-\sqrt{1-\operatorname{tr}Q_iQ_j})/2$ and the two perpendicular axes cost zero when assigned to the larger trace. Thus under universal failure $p_{\max}\le 1-(1-t)/u^2\le1-5/(12u^2)$.

Set $A=\sum p_i^2$, $B_3=\sum p_i^3$, $P=1-3A+2B_3$, $r=15/14$. Since $p_{\max}<1/2$, $P>0$. The sum of separations has conditional mean $3(1-t)(1-2A)/P$ on distinct triples, obtained by subtracting the three possibilities for a repeated pair. The identity
$$
 B_3-1/225=\sum_i(p_i-1/15)^2(p_i+2/15)
$$
and the exact upper bound on $p_{\max}$ give $(3r-2)A-2rB_3\ge r-1$. Hence the conditional mean is at least $3r(1-t)$. By Maclaurin's inequality the distinct probability $P=6e_3(p)\le P_0=182/225$, attained at uniform weights. Also $\mathbb E D=6e_3(\rho)$ by Cauchy–Binet, and repeated slots have zero determinant. Therefore the distinct conditional mean of $D$ is at least $6e_3(\rho)/P_0$.

If $t\le1/2$, the conditional mean of $e$ alone exceeds $9u^2/4$. For $1/2\le t\le7/12$, the conditional mean of $e+(2a/k)D$ exceeds that threshold because
$$
 3r(1-t)+\frac{12a}{k P_0}\,t(2t-1)^2-9u^2/4>0 .
$$
The least Bernstein control over 100 equal rational intervals is $225789311/3012100000000$. A passing triple or pair therefore exists. [Exact arithmetic](verify_four_pure.py)

## Mixed costs and a triple test

For general nonzero costs let $s_i=\operatorname{tr}A_i$, $\lambda_{1i}\ge\lambda_{2i}$ be the two largest eigenvalues of $A_i/s_i$ and $Q_i$ a top eigenprojector. Then $A_i\preceq s_i[(\lambda_{1i}-\lambda_{2i})Q_i+\lambda_{2i}I]$. The original POVM remains a kernel contact for the top cost rays. Apply the pure theorem with new traces $s_i(\lambda_{1i}-\lambda_{2i})$. The visibility is at least $u-(2+2u)\max_i\lambda_{2i}$, using $1-\lambda_{1i}\ge\lambda_{2i}$. In particular $\lambda_{2i}\le71/5000$ for every label guarantees $4891823/6250000>v_4^{\rm Hesse}$.

The harmonic estimate above permits unequal tail bounds and extends to a fixed triple drawn from *any* tuple, without requiring contact for the selected subset. In dimension $d=3$ or $4$, form $c_i=\lambda_{1i}-\lambda_{2i}>0$ and $b_i=(1-v)/d-\lambda_{2i}>0$. If
$$
 (h-m-l)_+^2 \le \frac d3\left(\sum_{i=1}^3\sqrt{b_i/c_i}\right)^2 ,
$$
this triple passes at $v$ for every assignment of its positive original traces. Indeed the three-ray cost with weights $s_ic_i$ is at most $(h-m-l)_+^2/\sum 1/(s_ic_i)$. In dimension four assign the spare column to the index maximizing $b_i s_i$. The total available budget is at least $(d/3)\sum b_i s_i$; use Cauchy–Schwarz. If the positive-minimum solution uses each slot exactly once this applies directly. If the minimum is zero, any perfectly excluding assignment passes since each used $b_i$ is positive. This criterion exploits heterogeneous spectra and the actual triple Gram, and leaves other labels unrestricted.
