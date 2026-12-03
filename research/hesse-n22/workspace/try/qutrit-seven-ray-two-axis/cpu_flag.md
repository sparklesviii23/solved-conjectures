# An anchored rotation suffices on every conditioned flag plus qubit geometry

**Exact.** Suppose a seven-ray set consists of one line $f$ (possibly repeated) and lines in $f^\perp$. If the set admits a nonnegative conditioning witness of ratio at most 2, the original rotation rule or the repeated-label rule reaches visibility $3/4$ for every admissible cost. This includes arbitrary nonuniform and direction-dependent costs, zero weights, repeated rays and equality at the conditioning cutoff.

**Exact quantitative form.** More generally choose any three distinct labels $f,i,j$. Here $f$ also denotes a unit representative of the anchor. Put $K=I-ff^*$, $p_i=Kq_i/\|Kq_i\|$, $p_j=Kq_j/\|Kq_j\|$ when the denominators are nonzero. Define
$$
 x=|p_i^*p_j|^2,\quad L=(1-\sqrt{1-x})/2,\quad
 b=\max_{k\in\{i,j\}}|f^*q_k|/\|Kq_k\|,\quad S=s_i+s_j .
$$
If every repeated-label assignment fails strictly, the actual anchored start with these three labels achieves at least $S D(x,b)$ whenever $D(x,b)\ge0$, with
$$
 D(x,b)=\frac{21/20-(111/10)L}{12}-\frac{\sqrt{x}}{2}b-b^2 .
$$
An anchored start is included among the 420 rotation candidates by choosing the identity rotation. Equivalently, a rotation in its two-dimensional free plane realizes this basis. In particular at $b=0$, any $x\le469/1369$ suffices, and $x\le1/3$ gives $D>1/400$. For $b\le1/125$ and $x\le1/3$, $D>1/6000$. For normalized costs in the residual, $S>1/26$ since every other trace is smaller than ten times each of $s_i,s_j$.

**Exact derivation.** Use the two-column polar basis of the normalized projected vectors $p_i,p_j$ in $K$. Its two columns each have leakage $L$ into the one-dimensional space complementary to their target within $K$. This follows by diagonalizing the $2\times2$ Gram matrix with diagonal $(1,1)$, giving squared diagonal of its square root $(1+\sqrt{1-x})/2$. Let $B_k=f^*Y_k f$, $B=B_i+B_j$, and $s_k=\operatorname{tr}Y_k$. Because $Y_kq_k=0$, its restriction to $K$ has diagonal entries $b_k^2 B_k$ and $s_k-B_k-b_k^2 B_k$ in the basis starting at $p_k$, where $b_k=|f^*q_k|/\|Kq_k\|$. Positivity bounds the off-diagonal magnitude by the square root of their product. The price on the chosen plane column is therefore at most
$$
 L(s_k-B_k)+b^2 B_k+\sqrt{x}\,b\sqrt{B_k(s_k-B_k)}.
$$
Here $2\sqrt{L(1-L)}=\sqrt{x}$. Summing and using $\sqrt{B_k(s_k-B_k)}\le s_k/2$ bounds the total plane price by $L(S-B)+(b^2+\sqrt{x}b/2)S$.

Keep those two plane assignments. Assign the remaining axis $f$ to one of the three labels $f,i,j$. Its best payoff is at least $\max(s_f/12,S/24-B/2)$ because $Y_ff=0$ and the mean of the last two choices is $S/24-B/2$. Take the convex combination of these two lower bounds with weights $1-2L$ and $2L$. Adding the two plane allowances $S/12$ cancels $B$ and yields at least
$$
 [S(1-11L)+s_f(1-2L)]/12-(b^2+\sqrt{x}b/2)S .
$$
In the residual, $10s_f>s_k$ for either plane label. Indeed, assigning $q_k$ to $k$ and the two perpendicular axes to $f$ costs at most $s_f$ and gives allowance $(2s_f+s_k)/12$. Thus $s_f>S/20$. Of the three assignments used in the bound, the two substitutions at the flag repeat a label and hence have strictly negative payoff in this residual. Whenever the lower bound is nonnegative, the original three distinct assignments on the anchored start attain it. This explicitly preserves the labeling of the rotation rule.

**Exact existence of the qubit pair.** In a flag-plus-qubit frame a full-rank conditioning witness has positive weight on the flag and positive total plane weight. The normalized weighted plane block is a qubit density matrix with eigenvalue ratio at most 2. Its Bloch vector has length at most $1/3$. Therefore the convex hull of the plane labels' unit Bloch vectors contains a vector of length at most $1/3$. Take the vector $v$ of minimum length in that convex hull. If $v\ne0$, its supporting plane perpendicular to $v$ represents it by at most three unit vectors with positive coefficients. If every pair of those unit vectors had dot product larger than $-1/3$, then $\|v\|^2>(4/3)\sum p_i^2-1/3\ge1/9$, contradicting minimality. A one-vector representation has length one and is already impossible. If $v=0$, Carathéodory gives at most four vectors, and the same strict inequality gives $\|v\|^2>0$. Thus some two rays in the anchor plane have squared overlap $(1+n_i\cdot n_j)/2\le1/3$. The theorem above applies to this triple, with the other four labels arbitrary.

**Float discovery.** Multiple independent nonlinear searches reached a nearly orthogonal flag, three equiangular latitude qubit rays of pairwise squared overlap about $1/3$, and three additional qubit rays clustered near their common pole. Their rotation scores approached $+0.00253$. The theorem proves the whole conditioned exact flag-plus-qubit family, and the explicit tilt inequality covers the indicated near-flag cases. Each geometry in the accompanying exact records means the projectors obtained by normalizing the saved decimal vectors exactly. The triple certificate itself holds without any assumption about other labels or a conditioning witness. [Search endpoints](cpu_multistart.json) · [Refined endpoints](cpu_family.json) · [Exact triples](cpu_flag_records.json)

**Exact replay.** From this folder, run the following. The exact archive checks the rational uniform thresholds and verifies the explicit tilted triples using outward square-root bounds. Perturbing the support-size calculation, the tilt threshold or the claimed fixed-case margin triggers an assertion. [Standalone verifier](cpu_flag.pyz)

~~~sh
archive="$PWD/cpu_flag.pyz"
(cd /tmp && python3 -IS "$archive")
(cd /tmp && python3 -IS "$archive" --mutations)
~~~
