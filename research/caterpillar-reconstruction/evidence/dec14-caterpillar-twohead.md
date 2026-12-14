# A leading 2 at a diagonal-gauge corridor

Use fast.md §§1–4 for the four-color spectral comparison at $q=0$ in characteristic zero. This supplement only addresses the first letter $f=2$; other letters may be arbitrary provided the following hypotheses hold. Write $W=2R$, with $R=f_2\cdots f_p\,aV$ after a common prefix, and use primes for the rival ending $bV'$. By twoprime.md all the $f_i$ from index 2 onward in this common prefix are divisible by three, and so are $a,b$. In particular R starts either at a zero (low) or a letter at least three (high).

We use these inputs from fast.md and its all-letter extension:
1. For $\rho_R$ denote its constant coordinates by $(X,1,1,Y)$ with $X=3r-2$, $Y=1-3r$. For a low start $r=1$; for a high start $r=0,-1,2,-4,5,\ldots$. In particular $X,Y$ are integers prime to three.
2. Its variation $\Delta\rho_R$ has order $m\ge6$; call its leading coefficients $(\Delta X,0,\Delta \rho_2,\Delta Y)$. The latter is nonzero, and $\Delta X=-\Delta Y,\Delta\rho_2=0$ at a high start; $\Delta X=0,\Delta\rho_2=-\Delta Y$ at a low start. We have
\[
              |\Delta Y|=|\lambda|3^p/D^2,\quad 0<|\lambda|\le2,
\]
where $\lambda=Y_V/X_V$ for integers prime to three, and D is the positive product of absolute reset denominators, also prime to three.
3. Use high coordinates for the fast graph at R (columns 1,2; variable rows 0,3). All entries are regular; the constant values of row 3 are $(z,1)$ with $z=1$ high and $z=0$ low. The leading coefficient of the **row 3 variation** is integral, or equivalently for our application: if the full graph variation starts at order m, its leading entries are integral. This last property comes from the variation propagation, not from integrality of each separate fast graph when 2's are allowed.

Then the comparison is impossible.

Indeed, set $u=2-h\in\{1,2\}$. After stripping $T_h$, the plane to compare is $B^u\Gamma_R$ with row $\rho_R B^{-u}$ up to scale. In the high chart the stripped graph row 0 is multiplied entrywise by $q^u$ times units, and row 3 by units with leading term one. Let d be the order of the row 3 variation at R, allowing infinity. Since the row annihilates its corresponding plane and $X\ne0$, the row 0 variation at R has order at least $\min(d,m)$.

Using (1) of fast.md with the two fast left rows normalized at color 1, the limiting spectral rows on this plane are
\[
          (1,0),\ (1,0),\ (1,-1),\ (1-2z,-1).
\]
Through order $k=\min(d,m)$ the **only** spectral-frame variation is $-2\Delta G_3$ at label 3, where $\Delta G_3$ denotes the row 3 variation of the unstripped graph at R. The possible $q^{-1/2}$ on color 0 is absorbed by its factor $q^u$.

For the row scalings use $a_j=\rho_R B^{-u} p_j$. At each fast label the color 0 term with X dominates: for $h=0$ it has order $-3/2$ by $p_{\pm,0}\sim\pm\sqrt q$, and for $h=1$ it has order $-1$ using (1) of fast.md. The second slowest right vector has coordinate 0 equal to $-2q^{2-h}(1+O(q))$, so
\[
       a_2(0)=-2X+2+Y=4+3Y,\qquad a_3(0)=Y.
\]
Here the slowest vector at coordinate 0 has order $3-h$, contributing zero even after stripping. Both limits are nonzero. Thus the spectral scaling coefficients $a_j/a'_j$ have leading possible changes at order m, respectively
\[
       c_F=-\Delta X/X\quad\text{(both fast labels)},\qquad
       c_2=\frac{2\Delta X-2\Delta\rho_2-\Delta Y}{4+3Y},
       \qquad c_3=-\Delta Y/Y.
\]

The same two-column frame comparison as in fast.md §3 applies. At $k<m$ two independent rows with no variation force zero variation of the basis change, which is impossible at row 3. At $k=m$ the basis change has first row $(-c_F,0)$ and second $(c_2-c_F,-c_2)$. Row 3 consequently requires
\[
 [q^m]\Delta w=\frac{c_3-c_2}{2}=
 \begin{cases}
  -2\Delta Y/[Y(4+3Y)],& R\text{ high},\\
  \Delta Y/2,&R\text{ low}.
 \end{cases}
\]
In particular $d=m$, so input 3 makes this an integer. At high starts the denominator $Y(4+3Y)$ is prime to three and of absolute value at least seven, impossible since $2|\lambda|\le4$. At low starts we must have $D=1,\lambda=-2$: all denominators away from three must be absorbed, and only $r_V=1$ achieves absolute value two. Thus V starts low and the prefix of R through the mismatch alternates low letters and letters at least four by (8)–(11) of fast.md, including the case in which the first reset is the only one. V and its rival start with two zeroes by fast.md §5. In this case the propagation in that section gives $d<m$, the final contradiction. That alternating argument needs only the corrected two-zero jets at the two suffixes and the indicated alternation, not an exclusion of arbitrary 2's further inside the tails.
