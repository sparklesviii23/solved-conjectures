# A uniform two-axis proof for orthogonal and nearly orthogonal flags

**Exact.** Suppose some subset of the rays consists of a flag ray $f$ and any finite number of rays in its orthogonal complex plane, and that this subset admits a nonnegative weighting with positive frame operator of condition number at most two. The two-axis rule succeeds at visibility **0.753** for every admissible cost. Additional rays and their costs can be arbitrary. The proof uses a mixture of three bases, each obtained from an anchored start by rotating two axes.

**Exact quantitative extension.** It suffices at visibility $3/4$ to find three labels $f,u,v$ with $|\langle f,u\rangle|,|\langle f,v\rangle|\le 1/60$, such that the normalized projections of $u,v$ onto $f^\perp$ have squared overlap at most $1/3$. All other rays are arbitrary. Both inequalities admit equality.

## Finding a pair in a conditioned plane

Normalize the weighted sum of the plane projectors to trace one. Its two positive eigenvalues have ratio at most two, by the condition on the flag and plane subset. Its Bloch vector therefore has length at most $1/3$. Choose the point of minimum norm in the convex hull of all plane Bloch vectors. If this point is nonzero, its supporting plane perpendicular to the point contains a face representing it. By planar Carathéodory it uses at most three rays. If the point is zero, three-dimensional Carathéodory gives at most four rays.

For either density matrix $S=\sum b_iP_i$ with $\sum b_i=1$, put $z=\sum b_i^2\ge 1/n$, where $n$ counts its positive weights. If every pair had squared overlap greater than $1/3$, then $\operatorname{tr} S^2>1/3+2z/3$. For the nonzero closest point we have $n\le3$ and $\operatorname{tr}S^2\le(1+1/9)/2=5/9$. For the origin, $n\le4$ and $\operatorname{tr} S^2=1/2$. Both cases give a contradiction. Thus two of the plane rays have squared overlap at most $1/3$.

## Three explicit bases

For the near-flag statement put $p=Q_f u/\|Q_f u\|$, $q=Q_f v/\|Q_f v\|$ and $c=|\langle p,q\rangle|$. Write $a=112/125$, $b=13/250$, so $a+2b=1$. The three bases and their assignments are as follows.

1. With mass $a$, use $f$ for its label. Assign the polar orthogonalization of the normalized plane pair $(p,q)$ to $u,v$. Each column has squared sine $L=(1-\sqrt{1-c^2})/2$ to its assigned projected ray. This follows by diagonalizing the unit-diagonal two-column Gram matrix.
2. With mass $b$, use $u$ for its label, assign the normalized projection of $f$ into $u^\perp$ to label $v$, and assign the line perpendicular to both $f,u$ to the flag label.
3. With mass $b$, interchange $u$ and $v$ in the second choice.

The last two options are in the rotation rule because any ordered orthogonal pair in an anchored complement can be obtained by rotating the other two columns. The three original rays are independent by $c^2\le1/3$ and their nonzero plane components.

Every label in this construction has effect trace one. Other labels have trace zero. For the flag, the compression of the simulated effect to $f^\perp$ is the sum with coefficient $b$ of the perpendicular lines to $p$ and $q$ in that plane. Its largest eigenvalue is $b(1+c)$.

If $u,v$ are exactly orthogonal to the flag, the compressed effect for $u$ has two orthogonal contributions. Their eigenvalues are $aL$ in the flag plane and $b$ in the flag direction, and the same holds for $v$. Each of $aL$, $b$, and $b(1+c)$ is strictly below $247/3000=(1-0.753)/3$ for $c^2\le1/3$. This proves the claimed all-cost visibility on the whole exact flag stratum.

For the tilted case put $x=|\langle f,u\rangle|$, $y=|\langle f,v\rangle|$. Write $e$ for the column of the polar pair assigned to $u$. Its projected squared length on $u^\perp$ equals $s=L+(1-L)x^2$. The remaining nonzero term in that compression has coefficient $b$ and comes from the normalized projection $f_v$ of $f$ into $v^\perp$. Up to phases, $f_v=\sqrt{1-y^2} f-yq$. Since $e$ is orthogonal to $f$, $|\langle Q_u e,f\rangle|\le x$. Hence $|\langle Q_u e,Q_u f_v\rangle|\le x+y\sqrt{s}$. The diagonal entries of the weighted Gram matrix of these two compressed vectors are at most $as,b$ and its off-diagonal magnitude is at most $\sqrt{ab}(x+y\sqrt s)$. For $\tau=1/12$, the inequalities
$$
 \tau>as,\qquad \tau>b,\qquad(\tau-as)(\tau-b)>ab(x+y\sqrt s)^2
$$
bound its largest eigenvalue strictly below $\tau$. The standalone checker verifies these inequalities by substituting the monotone upper bounds $c^2\le1/3$ and $x,y\le1/60$. Interchanging $x,y$ proves the same statement for $v$. Each compressed effect therefore pays its full cost at $3/4$, and a basis in the mixture has nonnegative payoff against any chosen cost.

## Isolated verification

The checker also tests the near-flag criterion by rational arithmetic on the saved input geometries listed in [the exact records](fixed_flag_cases.json), including the CPU joint-descent point 23. Its labels are zero-based. The ray directions are the exact dyadic coordinates read from the JSON, normalized projectively. [Standalone checker](fixed_flag.pyz) · [Replay](fixed_flag_replay.log) · [Rejected mutations](fixed_flag_mutations.log)

~~~sh
seven_dir="$PWD/try/qutrit-seven-ray-two-axis"
(cd /tmp && python3 -IS "$seven_dir/fixed_flag.pyz")
(cd /tmp && python3 -IS "$seven_dir/fixed_flag.pyz" --mutations)
~~~
