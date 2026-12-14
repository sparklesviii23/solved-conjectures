# Higher-rank scores cannot be discarded in qutrit projective simulation

**Exact result.** A complete normal cone can be found for the qubit tetrahedron with a separate flag in three dimensions. Every nonconstant tight witness at its simulation threshold has an invertible difference between each ordinary score and the flag score. This property excludes all tuples of rank-one scores even with arbitrary strengths, signs and a common Hermitian shift. If all scores are positive semidefinite, the flag score must be **positive definite**.

The obstruction persists for open sets of irreducible, linearly independent rank-one POVMs with 7, 8 or 9 outcomes. These are statements about optimal witnesses for individual POVMs. The starting visibility is about .798452, above the Hesse target. This does not identify a new minimizer of N22.

## 1. Three different rank questions

For Hermitian scores $W_i$, let $h(W)$ be the maximum score on one labelled orthonormal basis, allowing repeats. Put $D_v(X)=vX+(1-v)(\operatorname{tr}X)I/3$. For a POVM $E$, a tight witness at its threshold $V$ satisfies
$$
 \sum_i\operatorname{tr} W_i D_V(E_i)=h(W).
$$
A common Hermitian shift contributes its trace to both sides. A separate scalar offset on each label is not a gauge freedom because label counts can vary.

* A rank-two **effect** can be required with the labels fixed. For example take a plane trine of qubit projectors $P_1,P_2,P_3$ and an orthogonal flag $F$. The scores $P_1+F,P_2,P_3$ have minimum-trace majorant $I$. The unique maximizing POVM is $2P_1/3+F,2P_2/3,2P_3/3$. Indeed saturation puts each effect on the unit eigenspace of its score. Only the first can carry the flag, its cross block must vanish by completeness, and the three plane coefficients are unique by linear independence. This also works for the noisy optimization at any $0<v<1$ by using initial scores $P_1+F,(1+\alpha/(v+\alpha))P_2,(1+\alpha/(v+\alpha))P_3$ with $\alpha=(1-v)/3$. After depolarization the top eigenspaces are unchanged and all top eigenvalues equal $v+2\alpha$.
* For universal simulation one can split any positive effect spectrally and merge its labels after the simulation. The same refinement preserves both optimization values if one duplicates the score on each copy. An extreme fixed-label POVM satisfies $\sum_i(\operatorname{rank}E_i)^2\le9$ by counting supported Hermitian perturbations that sum to zero. In particular with at least seven nonzero outcomes an extreme qutrit POVM already has only rank-one effects.
* The dual **scores** behave differently. The example below has a unique optimizing POVM consisting entirely of rank-one effects, and nevertheless it forces higher-rank scores in every supporting witness. The rank of a minimum-trace majorant itself depends on the common shift.

## 2. The normal cone

Take the qubit tetrahedral projectors $P_i=(H+n_i\cdot\sigma)/2$, where $H=I-F$, $F=[f]$ and $n_i\cdot n_j=-1/3$ for $i\ne j$. The POVM has four ordinary effects $P_i/2$ and flag effect $F$. Use the [flagged tetrahedron constants](../qutrit-flagged-jung/Result.md)
$$
 s=1/\sqrt3,\quad d=\sqrt{2/3},\quad k=3+s,\quad L=2k-4/3,\quad
 q=\frac{L-\sqrt{L^2-4k^2/3}}{2k^2},\quad p=\sqrt{1-2q},\quad V=1-3q.
$$
Write
$$
 c^2=(1+s)/2,\quad e^2=(1-s)/2,\quad g=e^2+ce/p,\quad
 T=2(1-2q)+2qg,\quad \rho=\sqrt{8/9}.
$$
Here $c,e>0$, $2ce=d$ and $V=pd+qs$ by the quadratic for $q$ and $1-kq>0$.

**Theorem.** The threshold is $V=0.79845220447136\ldots$. After subtracting $W_F$ and applying a positive rescaling, the complete list of nonconstant tight witnesses is
$$
 \boxed{W_F=0,\qquad W_i=P_i+bI+gF,\qquad 1-T\le b\le T-1-\rho-g.} \tag{1}
$$
In this normalization $-.83<b<-.76$ and $.64<g<.66$. Both endpoints are included. In particular modulo common shifts the cone has precisely two extreme rays.

### A simulation whose entire support must be tight

Pick an unordered pair $i,j$ uniformly among the six pairs. In a phased orthonormal basis of the plane its unit vectors are $c e_+ + e e_-$ and $c e_+ - e e_-$. With $\eta$ uniform on the four complex fourth roots of unity and $a=\sqrt{2q}$ use the basis
$$
 u_i=(e_+ +p e_-+a\eta f)/\sqrt2,\quad
 u_j=(e_+ -p e_--a\eta f)/\sqrt2,\quad
 u_F=a e_- -p\eta f .
$$
Each ordinary label occurs with probability $1/2$. Conditioned on occurrence, its phase-averaged effect has flag entry $q$, plane trace $1-q$ and plane Bloch vector
$$
 q\frac{n_i+n_j}{2s}+p\frac{n_i-n_j}{2d}.
$$
Averaging over the other three labels gives $(qs+pd)n_i=Vn_i$. Hence the 24 bases simulate $D_V(E)$ including the flag by completeness. Tightness implies every one is globally maximizing for the witness.

### Recovering all entries from stationarity

Set $W_F=0$ by a common shift. At a maximizing assignment, variation of the two columns with labels $i,j$ by arbitrary complex unitary rotations gives
$$
 u_i^*(W_i-W_j)u_j=0.
$$
Use this first with the flag. In plane and flag blocks write $W_i=\left(\begin{smallmatrix}B_i&h_i\\h_i^*&\beta_i\end{smallmatrix}\right)$. The coefficients of $\eta,\bar\eta$ in $\sqrt2\, u_i^*W_i u_F$ are $-p(e_++p e_-)^*h_i$ and $a^2h_i^*e_-$. Both vanish by the four phases. Thus $h_i=0$. The constant part gives
$$
 e_+^*B_i e_-+p(e_-^*B_i e_--\beta_i)=0. \tag{2}
$$
We can order the pair with $i$ first, as interchanging it just changes the sign of $e_-$ and reindexes the phases. In this basis both ray projectors are real, so reality of the off-diagonal entry in (2) puts the Bloch vector of $B_i$ in $\operatorname{span}(n_i,n_j)$. The intersection for the three possible partners is the line through $n_i$. Consequently $B_i=\tau_i H+\ell_i P_i$, and (2) gives $\beta_i=\tau_i+g\ell_i$.

On the ordinary pair the stationarity condition now reads
$$
 (\ell_i-\ell_j)(c^2-p^2 e^2-2qg)=0.
$$
The second factor is positive. All $\ell_i$ equal $\ell$. Equal scores on all six pairs imply equal $\tau_i$ since $\tau_i+\tau_j$ is fixed. Replacing label $i$ by $j$ on its column would gain $-2cpe\ell$, so $\ell\ge0$. If $\ell=0$ the pairs score $2\tau$ and the constant assignments score $0$ or $3\tau$, forcing $\tau=0$. Otherwise divide by $\ell$ and put $b=\tau/\ell$. This proves the claimed form without imposing symmetry on the witness.

### The interval and sufficiency

A displayed pair basis scores $T+2b$ because $(c+pe)^2/2=1-2q$. A single ordinary column can score $1+b$. Three distinct ordinary labels can score $1+\rho+g+3b$ and three ordinary columns never exceed this. Indeed for any three tetrahedron vertices let $m$ be their mean, so $|n_j-m|=\rho$. The plane matrix $((1+\rho)H+m\cdot\sigma)/2$ majorizes their three projectors. For attainment the three qubit projectors with Bloch vectors $(n_j-m)/\rho$ sum to $3H/2$. Scaling by $2/3$ gives a Parseval frame of three columns, which extends by a third row to a unitary. Its three plane compressions attain equality. Repeated labels are covered by extending their set to three vertices.

These comparisons give the two bounds in (1). Conversely for $b$ in that interval, $T+2b>0$. Two identical ordinary labels score at most $1+g+2b<T+2b$. For distinct labels write $x,y$ for half the summed squared projections of the assigned columns on $e_+,e_-$. Both are at most $1/2$. Before the $2b$ shift, their score is bounded by
$$
 (1+s)x+(1-s)y+2d\sqrt{xy}+2g(1-x-y).
$$
At $(1/2,p^2/2)$ the derivative in $y$ vanishes and that in $x$ is positive. The tangent plane to this concave function bounds it by its value $T$ there. This exhausts the labelled bases. The target score at visibility $v$ is $2(v+(1-v)/3)+2g(1-v)/3+2b$, of positive slope. This also proves the threshold.

## 3. Why rank one fails

Each ordinary-minus-flag difference in (1) has eigenvalues $1+b,b,b+g$. Its determinant exceeds $1/80$ in the stated scale. Two matrices each of rank at most one have difference of rank at most two. The obstruction is invariant under any common Hermitian shift, even when individual strengths and signs are free.

In a positive semidefinite representation write the flag score as $C\succeq0$. The mean ordinary score is
$$
 C+(b+1/2)H+(b+g)F\succeq0 .
$$
Thus $C$ is positive definite. One realization takes $C=-bI-gF$, making all ordinary scores the pure $P_i$. If signed scores are allowed, rank two suffices simultaneously by taking $C=-bH$, making ordinary scores $P_i+(b+g)F$.

In the gauge (1) the unnoised minimum-trace majorant is $(1+b)H$ and for the depolarized scores at $V$ it is $(T/2+b)H$. Indeed the corresponding slacks on ordinary labels have exactly the kernels $P_i$ and the flag slack has exactly kernel $F$. The displayed POVM proves optimality and it is unique since the tetrahedral projectors are linearly independent on the plane. Adding $-bI-gF$ makes both majorants positive definite. This illustrates why majorant rank alone does not classify the problem.

There is also a convex-decomposition obstruction. If $W=\sum_k W^{(k)}$ with support values additive, tightness at this POVM forces every summand to be tight. Thus no such decomposition into common shifts of rank-one tuples can generate a nonconstant witness (1). In general $h(\sum_k W^{(k)})\le\sum_k h(W^{(k)})$, which gives the wrong direction for inferring the total test by adding the component inequalities.

## 4. Irreducible seven-, eight- and nine-outcome examples

Split ordinary labels into positive proportional copies to reach any of these counts, leaving the flag label alone. The threshold stays $V$ since splitting and merging commute with noise and preserve simulability. For any tight witness on the split POVM, choose one representative independently per original label with probabilities given by the splitting fractions. Every restricted tuple has support at most the full support. Its score on the original noisy measurement averages to the full support. Hence every such restriction is tight. If one restriction is constant, changing any one representative keeps it constant by (1), so all scores agree. Thus every nonconstant tight witness on the split frame has all ordinary-minus-flag differences invertible.

Normalize witnesses by $W_F=0,\ \sum_i\|W_i\|^2=1$. At this split measurement the compact family with even one singular ordinary difference has strictly positive minimum slack at $V$. Continuity gives the same strictness in a neighborhood at visibilities at most $V+\varepsilon$ near $V$, for some $\varepsilon>0$. At values below $V$ one can also use linear interpolation from $v=0$, where every nonconstant witness has strict slack. Indeed reporting labels independently at each column with probabilities $\operatorname{tr}(E_i)/3>0$ gives that measurement on every basis. Equality would force every assignment on every basis to score the same, implying constant scores.

For a fixed nonconstant tight witness duplicated over copies, the score strictly exceeds the support at $V+\varepsilon$ and still does for all nearby POVMs. So their thresholds are below $V+\varepsilon$ and their supports at threshold cannot have any singular ordinary-minus-flag difference. If desired the neighborhood can be taken with all thresholds above $v_H$ by compactness at any fixed $v_H<v'<V$.

Finally full-column-rank complex matrices of $n$ rows and three columns give rank-one POVMs by whitening on the right. Nonzero rows, pairwise nonorthogonality of whitened rows and linear independence of the $n$ outer products are open dense conditions for $n\le9$. The exceptional equations are polynomial after clearing denominators for the pair overlaps. None is identically zero. For any prescribed pair one can use two parallel nonzero rows and complete to full rank. For independence use the three coordinate vectors followed by sums $e_i+e_j$ and $e_i+\mathrm i e_j$ over pairs, taking as many as needed. Invertible whitening preserves independence. Perturbing the split frame therefore gives open sets of irreducible, extremal rank-one POVMs with the claimed obstruction. A common commuting projection would force each ray into its range or kernel, impossible for spanning, pairwise nonorthogonal rays.

## Replay

The proof of the normal cone and persistence is analytic. [The interval check](verify.py) verifies the isolated scalar signs using the earlier rational interval class. [The independent numerical check](active.py) builds the 24 bases, checks simulation and recovers a two-dimensional solution space from a 168 by 36 linear system. The numerical rank is not used as a proof.

~~~sh
python3 -IS verify.py
python3 active.py
~~~

[Exact scalar log](proof.log) · [Floating audit](active.log).
