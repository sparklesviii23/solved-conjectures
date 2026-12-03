# Three-reported-outcome measurements and the joint qutrit certificate problem

**Every three-outcome qutrit POVM, with arbitrary effect ranks, is projectively simulable at visibility $351/400=0.8775$.** The argument includes POVMs with fewer nonzero labels, limits, complex input effects, and the outcomes of any refinement merged back into three reports. The threshold exceeds the unrestricted Hesse target. This does not determine the sharp minimum on ternary POVMs.

## Which ternary qutrits need a simulation?

A convex decomposition into extreme three-label POVMs preserves both labeling and simulability. At an extreme point two supported ranges cannot meet nontrivially: a common rank-one projector can be transferred between the two effects with either sign for sufficiently small transfer. Therefore at most one effect has rank two or higher. A binary measurement is simulable in its spectral basis. Three nonzero rank-one effects summing to $I_3$ form a projective basis. In the only remaining case the ranks are $(2,1,1)$. Choose a line orthogonal to the two rank-one supports; its projector $F$ reduces all three effects and lies in the eigenvalue-one space of the first effect. If those two supports span less than a plane, the POVM is already commuting.

Consequently the nontrivial tuple has effects $B_i\oplus f_i$ on a plane and line with $f=(1,0,0)$. Write $B_i=c_i(I+n_i\cdot\sigma)/2$. A mixed plane effect can be spectrally refined in its own plane, retaining its report. For the rank pattern above the nonzero residual plane effects are already pure. The completeness equations are $\sum c_i=2$, $\sum c_i n_i=0$. The three directions thus lie in a Bloch plane through the origin, which a qubit unitary can make the real plane. More generally, a planar three-report POVM with mixed effects splits into positive and negative versions of each direction on the same great circle.

## A regular polygon and 4,032 algebraic nodes

Let $V=351/400$ and $b=877567/1000000$. The regular 256-gon of unit Bloch directions contains the disk of radius $V/b$, since $\cos(\pi/256)>V/b$. Replace each $n_i$ by a convex mixture of node directions averaging to $(V/b)n_i$. On these nodes, split the new nonnegative weights into vertices of $\sum c_i=2$, $\sum c_i n_i=0$, retaining each split report. Vertices use at most three linearly independent vectors $(1,n_i)$. It suffices at every vertex to simulate effects with plane blocks and line entries
$$
 \frac{V c_i+2e_i}{2}I+\frac{b c_i}{2}n_i\cdot\sigma,\qquad
 V f_i+e_i,\qquad e_i=(1-V)(c_i+f_i)/3.
$$
Here $f$ is always the same deterministic flag report, even when the rays or their weights change. For a repeated report sum its terms and count its flag contribution only once. Convex recombination gives $D_V(B_i\oplus f_i)$ exactly.

If at most two different reports occur on the plane, its two useful blocks commute: their Bloch vectors sum to zero. Any third reported plane block from the flagged scalar term is proportional to the identity. These effects are positive by $b\le V+2(1-V)/3$, and measuring a shared eigenbasis and sampling its response simulates the branch. This also handles all degenerate triangles.

At a vertex with three distinct reports, rotate so the flag-carrying label's node has angle zero. Relabel the other two in cyclic order. Put $a,b',c'$ for the positive integer arc lengths in units of $\pi/128$; each is less than 128 and their sum is 256. Reflection combined with interchanging the other labels permits $a\le c'$. These operations are physical rotations on the occupied Bloch plane, extending its planar reflections to qubit rotations in three-space. There are 4,032 possibilities. The three positive weights are the sines of the opposite arcs, normalized to sum to two; this follows by taking the cross product of the two rows of node coordinates.

## Exact vertex decomposition

A dephased, real branch effect is encoded by four coordinates $(t,x,y,l)$ for $[(tI+x\sigma_z+y\sigma_x)/2]\oplus l$. Its positivity is equivalent to $t\ge\sqrt{x^2+y^2}$ and $l\ge0$. Each node uses three binary branches with masses $\mu_{01},\mu_{02},\mu_{12}$ and one ternary branch with mass $\lambda=1-\sum\mu$. In a binary branch the two positive effects add to $\mu I$, hence their spectra give a projective simulation. The remaining ternary effects have individual trace $\lambda$ and sum to $\lambda I$. On normalization any trace-one three-outcome qutrit POVM is a mixture of labeled bases. Indeed, if all effects have rank at least two, the traceless supported Hermitian variations have total dimension at least nine against eight traceless sum equations. At an extreme point there is then a rank-one projector, and the complementary trace-one effects on its plane commute and are a mixture of the two assignments of their spectral axes.

The stored numbers are rationals with common denominator $10^{10}$. They specify the three binary masses, the trace $h$ of the first output of branch 01, three first-output line entries, and the three first-output Bloch vectors. To obtain ternary traces exactly, the traces of the first outputs in branches 01, 02, 12 are respectively
$$
 h,\qquad c_0+1-\lambda-h,\qquad c_1-\lambda-3\mu_{01}+h.
$$
In a branch the remaining output is $\mu I$ minus the specified output; in the ternary branch each effect is defined as the exact vertex target less its two binary contributions. These identities enforce all matrix equalities. Positivity of all nine resulting effects and positivity of the four masses are verified at every vertex. The node sines and cosines are enclosed by integer-square-root half-angle recurrences from $\cos(\pi/2)=0$, followed by complex multiplication with outward rational rounding. No grid extrapolation or numerical SDP enters the proof. Run `python3 -IS verify_ternary.py` next to `ternary_nodes.json`.

## A nearby upper bound for the same class

Take the three qutrit plane rays proportional to $(1,0,0)$, $(1,r,0)$ and $(1,-r,0)$, with $r=4327/2500$. Their weights are $1-1/r^2$ and $(1+r^2)/(2r^2)$ twice. Merge the sharp third-coordinate flag into the first plane report. This rational ternary POVM fails projective simulation at $8776051/10000000$. The dual certificate uses one common cost for the first ray and flag. Thus its twenty multisets of three reports from the four refinement labels reduce to the ten multisets on three distinct reports, with duplicated instances harmless. The costs annihilate the rays, all weights are positive and the effects sum to the identity. The minimum certified projective cost margin is $12225357/1562500000000000$. The fourth ray in the data is only a refinement of the first report; the witness costs on those two rays are exactly equal. Check with the general [strict gap checker](../../directional-selection/strict-gap/check_qutrit.py) on [ternary_upper.json](ternary_upper.json). Direct duplicate-cost equality can also be checked by reading the two identical rational rows. Hence the worst ternary qutrit visibility lies in $[0.8775,0.8776051)$. This example is above the Hesse benchmark and supplies an upper bound only for the ternary class.

## Consequence in dimension four

A ququart measurement with a common reducing line and at most three reports on its complementary qutrit is simulable at $1053/1249$. The flag can have any response distribution $f$. With $w=351/400$, $v=1053/1249$, use the qutrit simulation with weight $v/w$ on the three-dimensional block. The remaining desired scalar for each report is
$$
 (1-v)(c_i+f_i)/4 - (v/w)(1-w)c_i/3 \ \ge\ 0.
$$
These scalars sum to the remaining mass. On the line, independently assign the correct probabilities $v f_i+(1-v)(c_i+f_i)/4$.

Among three-reported-outcome ququart extremals, only rank pattern $(2,2,2)$ can be irreducible. A rank-three effect forces the remaining ranks at most one by the range-intersection condition and has a common reducing line orthogonal to their span. If the sum of ranks is four then completeness makes the measurement projective. In pattern $(2,2,1)$, write $E_3=tP$ with $P$ rank one. If $t=1$ a line already reduces the tuple. Otherwise whitening the remaining two effects by $(I-tP)^{-1/2}$ gives two rank-two complementary projectors. Each of their two-planes has a line orthogonal to $P$, where the whitening acts trivially; this line remains an eigenvalue-one line of the corresponding original effect. Binary extremals are projective.

For the outstanding irreducible $(2,2,2)$ pattern the Naimark complement does give a useful five-real-parameter model. Use a $4\times6$ Parseval matrix with two columns for each effect, and choose a complementary two-row isometry. Its three two-column blocks have polar decompositions that, by independent input unitaries in the blocks, replace the complement by $[\sqrt{C_1},\sqrt{C_2},\sqrt{C_3}]$ for a ternary qubit POVM $\sum C_i=I_2$. Conversely take its orthogonal complementary four-space and compress the three coordinate two-planes. This gives all the original POVMs up to a common output unitary. The three qubit Bloch vectors sum to zero when multiplied by their traces, so they can be put in a real Bloch plane; the square roots and a basis of the complementary four-space can all be real. Up to unitary, the interior parameters are two independent block traces and the three entries of the Gram of the first two traceless Bloch parts. This reduction alone leaves the visibility of the entire pattern unresolved.
