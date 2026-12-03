# Exact minimum for the entire threefold-symmetric sharp-flag family

Let $s\in[0,1]$ be the north qubit trace. Take the north frame vector $\sqrt{s}\,e_0$, three southern vectors $(\sqrt{1-s}\,e_0+\omega^j e_1)/\sqrt3$, and the sharp orthogonal qutrit flag. These are Parseval for every $s$. The **unique minimizing parameter** is $s=1/2$, the flagged tetrahedron, with exact visibility $v_{\rm tet}$. This excludes a continuum of nonplanar unequal-trace sharp flags from the global Hesse minimum. It covers the axial symmetry assumption, not arbitrary four-ray flags having three coincident trace values.

## An attaining-pair construction through the minimum

Write $v=v_{\rm tet}$, $q=(1-v)/3$, $k=\sqrt{1-2q}$, $x=1/\sqrt3$ and $h=\sqrt{2/3}$. The exact threshold equation is $qx+kh=v$. A symmetric tilted pair, after averaging the flag phase, has flag mass $q$ in each useful column. Its two qubit effects have traces $1-q$ and Bloch vectors $q m\pm k l$, where $m,l$ are any two orthogonal real unit vectors. This follows directly by taking the two columns $e_+/\sqrt2\pm(\sqrt{1/2-q}\,e_-+\sqrt q f)$ in the qubit spin basis for $m$, with the relative phase giving $l$.

Use a north-south pair with total probability $s$, and a south-south pair with probability $1-s$, uniformly within both orbits. Every label thus has the prescribed trace. Take the north pole as the vertical axis. For a north-south pair use $m$ with vertical component $x$ and radial component $h$ toward the southern label. Use $l$ with vertical component $h$ and radial component $-x$. The north column has the desired average vertical signal $v$. For a south-south pair set $m_z=-sx/(1-s)$, orienting its horizontal projection along the bisector of the two southern azimuths. Choose $l$ horizontal along their difference. The total vertical component of the pair means is zero. Each southern label therefore has the target vertical signal $-sv/3$, and the horizontal components point along the proper azimuths. The sum of the three southern radial signals is
$$
 R(s)=s(qh+kx)+q\sqrt{(1-s)^2-s^2/3}+(1-s)k\sqrt3.
$$
The required sum is $2v\sqrt{1-s}$. An excess can be removed exactly: rotate the entire measurement about the vertical axis by either sign of an angle whose cosine is the target-to-actual ratio, retaining outcome labels. The azimuthal components average out. The flag effect is correct by normalization.

Put $D=(1-s)^2-s^2/3$. The difference $R(s)-2v\sqrt{1-s}$ and its first derivative vanish at $s=1/2$ since $h^2=2x^2$ and $v=qx+kh$. Its second derivative is
$$
 \frac{v}{2(1-s)^{3/2}}-\frac{q}{3D^{3/2}} .
$$
On $[.42,.56]$ directed interval checks give $D>0$ and strict positivity of this derivative. Thus the construction works throughout that interval. Off the central point the excess is strict. For a small increase to $v'$, vary the north tilt-axis parameter $x'$ to keep $q' x'+\sqrt{1-2q'}\sqrt{1-x'^2}=v'$. Its derivative with respect to $x'$ at the base is $q-k/\sqrt2<0$. The strict radial and feasibility margins persist. This proves strictly greater visibility for every other parameter in the interval.

## Away from the central interval

For $s\ge12/13$ the heavy-qubit-label construction in Variational.md reaches .80. On $[0,12/13]$ take 78 equal parameter intervals. At zero use the four-ray .82 theorem. For the positive nodes the verifier reconstructs PSD unit-trace pattern mixtures and binary measurements and performs a residual repair against the **exact radical input**, yielding separate rational lower visibilities $b_j$.

On any interval $[l,h]$ use the smaller of its two nodal lower bounds, $b$. Interpolate the effects linearly in $s$ with mean at the given parameter. Every trace and every diagonal is exactly affine. Only the three southern off-diagonals change; their relative-to-trace operator error is at most
$$
 \frac{(h-l)^2}{32(1-h)^{3/2}(2-h)} .
$$
This follows by the interpolation remainder for $\sqrt{1-s}$ and the fact that the off-diagonal difference is traceless. At trial $v'=.798452205>v_{\rm tet}$ use mass $v'/b$ of the interpolant simulator. The inverse-$D_{1/3}$ residual is PSD when $3v'$ times that relative error is below $(1-v'/b)/3$. Every grid interval not wholly contained in the analytic central interval passes this strict check. Thus no estimate is extrapolated from a grid point across the tangency at the minimizer.
