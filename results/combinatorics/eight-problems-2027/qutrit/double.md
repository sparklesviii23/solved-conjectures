# Exact visibility for two intersecting trines and an optional axis

Use basis vectors $e_0,e_1,e_2$, put $\omega=\exp(2\pi i/3)$ and write $[u]=uu^*$ even for unnormalized columns. For $0\le s\le1$ let the effects be
$$
E_0=(1-s)[e_0],\qquad E_{jk}=\tfrac13[\sqrt{s/2}\,e_0+\omega^k e_j],
\quad j=1,2,\quad k=0,1,2.
$$
Write $p=(1-s)/s$ for $s>0$. The noisy effects at visibility $v$ are $vE+(1-v)(\operatorname{tr}E)I/3$. We ask when they are mixtures of labelled orthonormal bases, with repeated labels allowed. Here are three exact results, with the algebraic numbers specified below.

| Measurement | Critical visibility |
|---|---:|
| $s=1$, the complete [six-ray determinant equality class](max-volume.md) | $0.82861900907045136077\ldots$ |
| $s=25/28$, the [seven-ray common-cap obstruction](https://github.com/sparklesviii23/solved-conjectures/blob/c30e8299d1a18b728d2977c32ea58681af36a98a/research/hesse-n22/workspace/try/qutrit-cap-game/Result.md) | $0.82540277419794925393\ldots$ |
| Minimum over the entire family | $0.82371444350782132018\ldots$ |

The minimizing ratio is $p=0.32951407101190166086\ldots$. The family therefore stays above the Hesse visibility even at its worst member. This does not resolve question 3 for other six-ray frames.

## Two types of bases

Average any experiment over independent third-root phase changes on $e_1,e_2$, interchange of the two coordinates and complex conjugation, transporting the labels accordingly. Call labels $jk$ the wing labels, with wing $j$. For any one of the six resulting effects, multiply the matrix by three and remove its label phase. It then has real coherence only between $e_0$ and its own wing. We record the three diagonal entries in the order center, own wing, other wing and the coherence in this scaled matrix.

**No axis label.** Take positive $x,t,z$ with $x^2+t^2+z^2=1$. Give $u=(x,-t,z)$ a label on wing two of phase one. On wing one use two labels whose phases in a rotated coordinate are $\exp(\pm i\pi/3)$. For these two labels use the two eigenvectors of the compression to $u^\perp$ of
$$
Y=i(e_1e_0^*-e_0e_1^*),
$$
with the positive eigenvalue assigned to the positive phase. Rotate back so the phases are allowed roots. The compressed eigenvalues are $\pm z$, since the compression has trace zero and determinant $-z^2$. The total real coherence, aligned with the labels, is $xz+xt/2+\sqrt3\,z/2$. Indeed the first pair uses the two wing-one coherence observables $X/2\pm\sqrt3 Y/2$, with $X=e_1e_0^*+e_0e_1^*$, and these observables measure twice the real coherence. The sum of own-wing diagonals is $1-t^2+z^2$. The averaging therefore gives
$$
\left(\tfrac12,\tfrac{1+w}2,\tfrac{1-w}2\right),\quad
g=\tfrac14(xt+\sqrt3 z+2xz),\qquad w=z^2-t^2.
$$
The factor $1/2$ in passing from total statistics to the scaled matrix comes from six labels and the factor of three.

**One axis label.** Put
$$
a=\sqrt{(1-v)/3},\quad L=\sqrt{1-2a^2},\quad J=(1+L)/2,\quad
h=aJ,\quad d=J^2-L^2.
$$
Use the real orthonormal columns
$$
u_0=(L,-a,-a),\quad u_1=(a,J,J-1),\quad u_2=(a,J-1,J)
$$
labelled by the axis and the two wings of phase one respectively. The axis averages to $\operatorname{diag}(L^2,a^2,a^2)$. The scaled wing statistics are
$$
(a^2,J^2,(J-1)^2),\quad h.
$$

Mix these two experiments with probabilities $s,1-s$. The target statistics are the same mixture of
$$
(1/2,(1+v)/2,(1-v)/2)\quad\text{and}\quad(a^2,L^2,a^2)
$$
for the diagonal, with target coherence $v\sqrt{s/2}$. Consequently simulation holds if
$$
w=v-2dp,\qquad g+ph\ge v\sqrt{(1+p)/2}.                       \tag{1}
$$
Any excess coherence can be removed by random conjugation by $\operatorname{diag}(-1,1,1)$, without changing the classical labels.

## Specifying the three numbers

Introduce $b,r>0$, $N=\sqrt{1+p}$ and solve
$$
\begin{aligned}
x^2+t^2+z^2&=1, &t+2z&=2rx,\\
x&=2(r+b)t,&\sqrt3+2x&=2(r-b)z,\\
z^2-t^2&=v-2dp,&g+ph&=vN/\sqrt2.
\end{aligned}                                                    \tag{2}
$$
In the first two rows of the table set $p=0,3/25$ respectively. In the last row use
$$
N(bd/2+h)=v/(2\sqrt2).                                         \tag{3}
$$
Take the roots in the following neighborhoods, using the isolating boxes in [check_double.py](check_double.py) to specify them exactly.

| $p$ | $x$ | $t$ | $z$ | $b$ | $r$ |
|---|---:|---:|---:|---:|---:|
| $0$ | .404630 | .061871 | .912385 | .938646 | 2.331319 |
| $.12$ | .422541 | .070029 | .903634 | .795457 | 2.221439 |
| .329514 | .447789 | .083340 | .890247 | .605364 | 2.081151 |

Equation (1) now gives the lower bound in each case.

## The matching obstruction for all label assignments

For wing $j$ and phase $\zeta$ define the score matrix
$$
W_{j,\zeta}=b[e_j]+\zeta e_je_0^*+\bar\zeta e_0e_j^* .
$$
For the axis use $W_0=\sigma I+y[e_0]$, where
$$
M=b(1+w)+4g,\qquad y=J/a-(bJ+a)/L,\qquad
\sigma=M-2bJ^2-4h-yL^2.
$$
The score is the sum of traces of score matrices against corresponding effects. Both experiments above have score $M$. The noisy target's score increases strictly in $v$ with these matrices held fixed, by the displayed target statistics and $b,y>0$. It suffices to show that no labelled basis scores more than $M$.

First consider a basis with no axis label. If all labels use the same wing its score is at most $b+2$ by Cauchy–Schwarz. Otherwise there is a pair on wing one and a single label on wing two after a possible swap. Let the third column's coordinate magnitudes be $X,T,Z$ and choose its center real nonnegative. If both pair labels are identical, the score is at most $2b+2X(T+Z)\le 2b+\sqrt2$.

For a pair of different labels again center their phases at $\pm\pi/3$. Write the second coordinate of the single column as $u+iv'$ where $u^2+(v')^2=T^2$. The trace of the compressed $Y$ has absolute value $2X|v'|$ and the determinant is $-Z^2$ by complementary minors. The difference of its two diagonal entries in any orthonormal basis is at most its eigenvalue gap. The score is therefore at most
$$
b(1-T^2+Z^2)+2XZ-Xu+\sqrt3\sqrt{Z^2+X^2(v')^2}.
$$
If $Z<\sqrt3 XT$, then $Z\le1/\sqrt3$, by $2XT\le1-Z^2$. The last two terms are at most $2\sqrt{Z^2+X^2T^2}\le1+Z^2$ by Cauchy–Schwarz. This gives a total at most $(4b+7)/3$. Otherwise the last two terms are at most $XT+\sqrt3 Z$. Indeed maximize $l+\sqrt{3}\sqrt{Z^2+X^2T^2-l^2}$ over $0\le l\le XT$, which is increasing under this condition.

It remains to maximize the quadratic
$$
b(1-T^2+Z^2)+2XZ+XT+\sqrt3 Z
$$
on the unit sphere. Its gradient at $(x,t,z)$ is $2r(x,t,z)$ by (2). Subtracting $r(X^2+T^2+Z^2-1)$ makes it strictly concave since $r>b$ and
$$
r-\frac1{4(r+b)}-\frac1{r-b}>0 .
$$
This gives maximum $M$.

With three or two axis labels the bounds are $3\sigma+y$ and $2\sigma+y+b+1$, respectively. With one axis label and two labels in the same wing the score is at most
$$
b+\sigma+yF+2\sqrt{1-F}\le b+\sigma+y+1/y,
$$
where $F$ is the squared center magnitude of the axis column. The coherence bound follows by Cauchy–Schwarz on the other two columns. All scalar bounds used here are strictly below $M$ as verified in the checker.

With one axis label and both wings, choose phases one by a diagonal unitary and abbreviate the scores by $W_0,W_1,W_2$. Set
$$
D=\sum_{k=0}^2 W_k[u_k].
$$
This is real symmetric. Symmetry under wing interchange reduces the check to $D_{01}=D_{10}$, precisely the equation defining $y$. Also $(D-W_k)u_k=0$. Each complementary principal two-by-two submatrix obtained by dropping coordinate $k$ is positive definite by the checked inequalities. As the $k$th coordinate of $u_k$ is nonzero this proves $D\succeq W_k$. Taking traces on an arbitrary basis yields the upper bound $\operatorname{tr}D=M$. This proves all three matching upper bounds.

## Minimization over the whole family

Fix the last solution of (2)–(3), with parameter $p_*$ and keep its $v,t$ fixed. For $0\le p\le1$ use
$$
Z=\sqrt{v+t^2-2dp},\quad X=\sqrt{1-v-2t^2+2dp}.
$$
They are positive. Take the no-axis experiment at $X,t,Z$. The excess in (1),
$$
f(p)=\tfrac14(Xt+\sqrt3 Z+2XZ)+ph-v\sqrt{(1+p)/2},
$$
vanishes at $p_*$. Its derivative also vanishes there. By stationarity on the sphere the derivative of $4g$ at this point is $-b$ times the derivative of $w$, or $2bd$. Now use (3). Finally
$$
4 f''(p)=\frac{v}{\sqrt2(1+p)^{3/2}}
-d^2\left(\frac{t+2Z}{X^3}+\frac{\sqrt3+2X}{Z^3}+\frac4{XZ}\right)>0
$$
by bounding the positive term below by $v/4$ and evaluating the other terms on the full interval. This proves (1).

For $p>1$ keep the no-axis experiment at $p=1$. Use one unit of the original axis experiment per unit of the no-axis experiment and $p-1$ units of the following variant. Its two wing columns are $(a,L,R)$ and $(a,R,L)$ with $|R|=a$ and $\Re R=-a^2/(2L)$. Then $a^2+2L\Re R=0$. Complete these two orthonormal columns by a third column, assigned the axis label. The axis statistics are unchanged by row normalization. The scaled wing statistics of this variant are $(a^2,L^2,a^2)$ and $aL$. Thus the diagonal condition still holds, and the achieved left side of the coherence inequality grows with slope $aL>v/4$, while the right side has derivative at most $v/4$. The case $s=0$ is projective after splitting outcomes. This proves the claimed minimum.

## Consequence for six-ray contact costs

For the six-label case $p=0$ the simulation at $V=0.82861900907045\ldots$ excludes a neighborhood of the entire determinant equality class. Suppose the actual contact rays $P_i$ can be matched after a unitary to its rays $P_i^0$ with
$$
1-\operatorname{tr}(P_iP_i^0)\le .01427
$$
for each $i$. For costs $A_i\succeq0$ annihilating the actual rays we have $\operatorname{tr}(A_i P_i^0)\le .01427\operatorname{tr}A_i$. In the simulated basis distribution the expected contact loss at $.79313$ is at most
$$
\tfrac12\sum_i\operatorname{tr} A_i
\left(.01427V+\tfrac{1-V}3-\tfrac{1-.79313}3\right)<0
$$
unless all costs vanish. Here $V$ denotes the exact first root. This is a contact exclusion, independent of the actual weights. In particular compactness and the determinant classification imply that any separating six-ray frame must have maximum triple determinant at least $4/9+\epsilon$ for some absolute $\epsilon>0$. Indeed a convergent subsequence approaching $4/9$ would have a resolving limit in the equality class, with all weights positive, hence eventually lie in the excluded neighborhood.

## Verification

Run `python3 -IS check_double.py`. The checker uses rational intervals and integer square roots. The variables in order are $x,t,z,b,r,v,p,a,L,N$. Along with (2) and the equation for $p$ it enforces $3a^2=1-v$, $L^2+2a^2=1$ and $N^2=1+p$. Three rounded Newton steps select rational centers. In each closed box of radius $10^{-30}$ the map $u\mapsto u-BF(u)$ has derivative of maximum row-sum norm below $1/2$ and moves the center by less than half the radius. Here $F$ denotes the equation residuals and $B$ is the exact inverse of the midpoint Jacobian of the box. The contraction theorem gives existence and uniqueness inside each box. All interval evaluations use the isolated roots. The algebra of the constructions and the reduction to these inequalities are mathematical arguments.
