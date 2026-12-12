# One ternary polynomial construction at Hesse and the flagged tetrahedron

**Exact restricted theorem.** Restrict the input to the nine Hesse rays with weights \(u_i=1\), or four qubit tetrahedron rays with \(u_i=3/2\) and a perpendicular flag with \(u_f=3\). Use \(\sum u_iP_i=3I\). Allow unitary changes, phases, permutations and padding by duplicate contacts with zero weight. The same real positive semidefinite coefficients in three existing ternary blocks attain the exact visibility
\[
 t_H=(1+4\cos(\pi/9))/6
\]
on this two-frame test with arbitrary contact costs. The flagged test actually attains \(1-3q>t_H\) below. Hesse fixes the upper bound. The construction also permits splitting any contact into proportional parts within the slot limit.

We require trace balance and completeness on all triples of the two test frames, with nonzero total mass on each frame. We normalize by that mass on the given frame. These conditions suffice for the restricted separation test. Global coefficient matching in a polynomial proof imposes further conditions at other tuples. This calculation rules out an incompatibility of the two individual local strategies in the given generators. It does not settle the unrestricted visibility.

## Matching the generators

Write \(V=[v_0,v_1,v_2]\), \(G=V^*V\), \(D=\det G\), \(x_{ij}=|G_{ij}|^2\). Use a real linear combination of generator rows as a vector. Its outer product contributes the positive semidefinite coefficient matrix \(cc^\top\) when the combination uses coefficients c. Use sums of these squares, always with the existing multiplier \(u_0u_1u_2\). The representative assigned slot is 0. Ordered permutations cover every assignment. This is the T rule of [Section 3](../qutrit-three-quarters/Result.md).

For each column h the available combinations include
\[
 E_h=V\operatorname{adj}(G)e_h,\quad J_h=DV e_h,\quad K_h=DVG e_h,
 \qquad x_{ij}E_h,\quad x_{ij}J_h\quad (i<j).
\]
All five types transform by the phase of \(v_h\). The [row check](rows.py) expands the cofactor and determinant supports using the edge encoding of the [stored certificate](../qutrit-residual-compression/v763.gz). All 36 required monomials lie among the 50 rows of block 8 for \(h=0\), block 5 for \(h=1\), or block 4 for \(h=2\), with at most five edges per row. These are zero-based block numbers. This step uses only the available rows. It changes their Gram matrices.

All the displayed vectors vanish for dependent triples. Indeed \(G\operatorname{adj}(G)=DI\) and \(\ker G=\ker V\). On independent Hesse triples \(D=3/8\), all three \(x_{ij}=1/4\), and the characteristic polynomial is \(z^3-3z^2+(9/4)z-3/8\). Take the real interpolant
\[
 a+bz+cz^2=(8/3)\sqrt z
\]
on its spectrum. Thus \(F_h=aE_h+bJ_h+cK_h\) is the corresponding polar column \(VG^{-1/2}e_h\).

For each pair \(i<j\) use the scalar
\[
 \ell_{ij}=3(x_{ij}-1/4)-(9/5)\sum_{r<s}(x_{rs}-1/4).
\]
It vanishes on Hesse triples. An independent flagged triple contains one plane pair and one flag. Its three overlaps are a permutation of \((1/3,0,0)\), so \(\ell_{ij}\) is the indicator that \(i,j\) are the plane pair. Call the flag index k.

Fix a reference gauge with \(v_i^*v_j=x=1/\sqrt3\). At this reference tuple \(D=2/3,\ E_i=v_i-xv_j,\ J_i=Dv_i\). Thus \(E_i,J_i\) span the real plane of the pair, as do \(E_j,J_j\). Also \(J_k=Dv_k\). For each h choose a real linear combination \(L_{ij,h}\) of \(E_h,J_h\) matching \(F_h\) on this reference tuple. In the flag position \(F_k\) is a real multiple of \(v_k\). These coefficients depend only on indices and x. Therefore
\[
 F_h-\sum_{i<j}\ell_{ij}L_{ij,h}
\]
is an allowed vector. It is the Hesse polar column on independent Hesse triples and zero on every flagged triple. Phase covariance and unitary equivariance extend the verification to all gauges.

## The second set of squares

Let q be the smaller root of
\[
 (1-(3+x)q)^2=(2/3)(1-2q).
\]
The bounds \(0.06718<q<0.06719\) and \(1-(3+x)q>0\) follow by direct substitution with rational bounds on x. In the same reference gauge set
\[
 e_\pm=(v_i\pm v_j)/\sqrt{2(1\pm x)}.
\]
Use the two bases indexed by \(\sigma=\pm1\), each with probability one half. Their columns for i, j and k are respectively
\[
 e_+/\sqrt2\ \pm\big(\sqrt{1/2-q}\,e_-+\sigma\sqrt q\,v_k\big),
 \qquad \sqrt{2q}\,e_- -\sigma\sqrt{1-2q}\,v_k ,
\]
where the plus choice is for i. The three columns are orthonormal by inspection of their coordinates in \(e_+,e_-,v_k\).

The sign average splits each column effect into a plane square and a flag square. Express its plane vector as a real combination of \(E_i,J_i\) in the reference gauge, and its flag vector as a real multiple of \(J_k\). Multiply each of these two vectors by \(\ell_{ij}\) before squaring. Do this for each possible plane pair and add the resulting squares to the first construction. Each square uses just one phase, so the resulting effects transform correctly under all rephasings. Exchanging the plane indices preserves the effects after relabeling. Thus one fixed list of coefficients works for both frames. For every independent triple the three effects sum to I with unit traces, and for every dependent triple they all vanish.

## Averaging the assignments

At Hesse the 72 unordered independent triples are equiprobable. Each ray occurs in 24, and the zero-sum identity of the [local theorem](../qutrit-hesse-local/Result.md) gives average effect \((t_HP_i+(1-t_H)I/3)/3\) for label i, including the trials on which it is unused. In detail the zero sum for \(B_{Ji}=L_{Ji}+3Q_iL_{Ji}Q_i\) implies the same for \(L_{Ji}\) by invertibility of this linear transformation.

On the flagged frame the six plane pairs are equiprobable. Each plane label appears with probability \(1/2\). Conditional on appearing, its flag entry is q and the assigned ray entry is
\[
 [1-(1-x)q+\sqrt{2/3}\sqrt{1-2q}]/2=1-2q.
\]
The plane block is diagonal on that ray and its orthogonal complement. Indeed the three other tetrahedron rays are cycled by a rotation of order three about that ray, and the construction respects the rotation. Hence the other plane entry is q. By completeness the flag effect has plane block \(qI_2\) and flag entry \(1-2q\). These are exactly the depolarized input effects at \(1-3q\). Splitting a ray preserves the calculation because a product of the three weights is used and a triple with two copies of a ray has zero contribution.

For costs \(A_i\succeq0,\ A_iP_i=0,\ s_i=\operatorname{tr}A_i\), the mean loss at \(t_H\) is \((t_H-v)\sum_i u_i s_i/9\) on a frame simulated at v, so it is nonpositive on both. Conversely the [sharp Hesse upper bound](../qutrit-sharp-polar/Result.md) with \(A_i=I-P_i\) excludes any higher common visibility even over all bases. This proves sharpness for the restricted test.

## Checks

From this directory run

~~~sh
python3 -IS rows.py
python3 numerics.py
~~~

[Exact row and root log](rows.log) uses only the standard library and the stored generator file. [Independent floating-point checks](numerics.log) use NumPy to evaluate all ordered triples after rephasing and a unitary change, including a split flagged frame. They check balance and all target effects. The proof uses the algebra above.
