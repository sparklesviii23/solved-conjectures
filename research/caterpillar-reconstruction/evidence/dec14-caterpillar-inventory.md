# Full integer inventory of an arbitrary diagonal-gauge corridor

Additional result for Bingham et al., arXiv:2610.31785v1,
Conjecture 6.1, continuing dec14-caterpillar-gauge.md. Only the
four-color scalar is required. The ordered endpoints are recovered
there; this note recovers **the multiset of all letters**, without
any bounds. It also gives further ordered families.

## 1. A fourth-power determinant determines the inventory

Use k, $B_c$, $\omega_j$, M as in gauge.md §1. Let integers $n_j$
be the multiplicity differences for letter j between two candidates,
zero for all but finitely many j. The recovered length, total exponent,
and the determinant computation of gauge.md §5 give
\[
       \sum n_j=\sum j n_j=0,\qquad
                  \Big(\prod_{j\ge0}\omega_j^{n_j}\Big)^4=1
                    \quad\text{in } k=\mathbb F_3(q).           \tag{1}
\]
We prove these three identities imply all $n_j=0$. If not, divide
the $n_j$ by their common maximal power of three; (1) still holds
by injectivity of Frobenius. Now at least one $n_j$ is nonzero mod 3.
Use logarithmic differentiation on the two normalizations
\[
 \Omega_j=B_0^j\omega_j
    =1+q^{j-3}+q^{-2}(B_0/B_2)^j+q^{-1}(B_0/B_1)^j,
 \qquad R_j=q B_1^j\omega_j=1+B_1^j L_j ,
\quad
 L_j=\sum_{c=0,2,3} q^{1-c} B_c^{-j}.
\]
By (1), $\sum n_j\Omega'_j/\Omega_j$ and
$\sum n_j R'_j/R_j$ both vanish. At q=0 we have
$B_0/B_2=q(1+O(q^2)), B_0/B_1=q(1+O(q))$. At a root $\alpha$
of $P=q^2-q-1$, each $L_j$ is regular and $B_1=(q-1)P$ has a
simple zero. For $j\ge6$ this gives
\[
          q\Omega'_j/\Omega_j=0\bmod q^3,\qquad
          R'_j/R_j=0\bmod P^5 .
\]
For $0\le j\le5$ the same two residues exist. Taking the three
coefficients of the first residue and the coefficients at powers
1,2,4 of q in the unique representative of the second of degree
below ten gives, in ascending j order, the six rows
\[
 \begin{pmatrix}
 0&1&1&1&2&0\\
 1&1&0&0&2&0\\
 2&2&1&1&0&0\\
 0&2&0&2&1&2\\
 0&1&1&0&0&0\\
 0&0&2&0&2&0
 \end{pmatrix}
\]
of full rank over $\mathbb F_3$. Thus the first index f with
$n_f\not\equiv0$ is at least six.

At q=0 the first three nonconstant terms of $\Omega_f$ are
$q^{f-3}+q^{f-2}+q^{f-1}$. In the logarithmic derivative multiplied by
q these terms still contribute linearly through degree $f-1$ since
$2(f-3)>f-1$. Therefore
\[
          3\mid f,\qquad n_{f+1}=-n_f,\qquad n_{f+2}=0
                                      \quad\text{modulo three}.  \tag{2}
\]
Now use the second identity at $\alpha$. Through order $f+1$ the
summands again contribute linearly. By (2) their sum is
\[
                   n_f B_1^f (L_f-B_1L_{f+1})'
                                       \pmod{P^{f+2}} .
\]
This requires **both** first and second derivatives of
$L_f-B_1 L_{f+1}$ to vanish at $\alpha$. They depend only on f
modulo 24: the nonzero $B_c(\alpha)$ for $c\ne1$ have orders dividing
eight and differentiation through order two only requires the
exponents modulo three. The first derivatives in the eight classes
are
\[
\begin{array}{c|rrrrrrrr}
 f\bmod24&3&6&9&12&15&18&21&0\\\hline
 (L_f-B_1L_{f+1})'(\alpha)&0&\alpha-1&-1&1-\alpha&\alpha&
                          \alpha+1&\alpha+1&-1.
\end{array}
\]
In the only remaining class 3 the second derivative is $-\alpha$.
This contradiction proves (1) determines all multiplicities.
The short arithmetic replay inventory.py calculates these residues
and derivatives directly, with no sampling of words or exponents.
Consequently equality of the gauge data gives actual equality of M
in (6) of gauge.md, not just projective equality.

## 2. Stripping further letters

One can always strip a first letter $f\le3$, detecting it exactly
against any larger letter. For the additional case $f=3$, use the
normalization in gauge.md §2 at q=0. On the large-letter line H,
normalize the output y of (1) there by $y_0-y_3=1$. Then
\[
        y_0=-1+\kappa q+O(q^2),\quad y_1=O(q^2),\quad
        y_2=y_0+1-y_1 .
\]
The bound on $y_1$ follows directly from the order $-3$ in (7).
Applying $A_f$ back to y gives the prior input up to scale.
Its coordinate 1 has order at least one after normalization, while
the normalizing difference has order three. Hence
\[
            (x_0 B_0^f y_0+x_2 B_2^f y_2+x_3B_3^f y_3)/q^3
                              \equiv0\bmod q.
\]
This is $-[f=3]+\kappa+1=0$, detecting three as claimed.

Furthermore, if two first letters $4\le f<g$ are possible then
$3\mid f$. To see this take the fixed initial vector $d_0=(1,0,0,-1)$
on the right, with $\epsilon=q-1$ as in gauge.md §4. Normalize the
dark component to $d_0$. Every suffix after the inverse updates has
coordinates 1 and 2 in $O(\epsilon^2)$ by (13) there for positive
letters; a zero preserves this by its dark-bright coupling of order
three. For the first f, the average $\theta$ in (1) of gauge.md is
\[
        \theta=(q^{3-f}-1)/(q^{3-f}+1)+O(\epsilon^2)
\]
because the normalized input has dark component $d_0$ and bright
part $O(\epsilon^2)$. For $3\nmid f$ it has order one, so the
normalized output has coordinates 1 and 2 of exact order $f+1$ by
that same inverse formula. A larger g would yield order at least
$g+1$, impossible.

Thus any corridor with no two **distinct** letters $4\le f<g$ in
its inventory satisfying $3\mid f$ is recovered in full order,
against unrestricted rivals. Indeed the first mismatch, after
stripping the common prefix, would give such a pair by the tests
just proved, contrary to the recovered inventory. This includes
all letters $0,\ldots,6$, arbitrary many 2's, 3's and 4's, and
independently unbounded letters not divisible by three. Multiples of
three at least six are also allowed if they occur only at the largest
letter value. As in gauge.md this extends the allowed single join
of rays.md §6, not the unrestricted scalar theorem.
