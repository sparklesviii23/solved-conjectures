# Spectral row slopes for a zero immediately after the first letter

This supplement to fast.md and twohead.md uses their notation and only their spectral-frame calculations, not their later integrality arguments. It addresses the ordered four-color spectral corridor problem; it is not an unrestricted scalar reconstruction. Suppose in the purported unequal comparison $W=fR$ against $W'=fR'$ the first letter of R and R' is zero. Let $h\in\{0,1\}$ with $f\ne h$, and let $m=m_R$ be the q-order of the slow row discrepancy. As in fast.md §§2–4 the constant row $\rho_R$ is $(1,1,1,-2)$ and its variation at order $m$ has entries $(0,0,-\Delta Y,\Delta Y)$ with $\Delta Y\ne0$. Use superscripts H and L for the high and low graph coordinates at R, respectively. Write $d$ for the order of the row 3 discrepancy in high coordinates for positive f, or the full low graph discrepancy for f zero.

We use the frame identity $F'=C_{\rm diag} F E$ of fast.md §3, with F the four spectral rows applied to the graph after stripping $T_h$ (so the graph plane has been acted on by $B^{f-h}$). The same symbol E denotes its two-by-two change of basis, not a visit type. All spectral scale coefficients below are changes from 1. In particular $E-I$, not E, is the additive infinitesimal. Throughout, products of discrepancies can be ignored through one order past their leading order since $m\ge6$.

## 1. Positive first letter

For $f\ge1$ the tests in fast.md §§3,4 and twohead.md, up to but not including integrality, give
\[
 d=m+f-3\quad(f\ge3),\qquad d=m\quad(f=2),\qquad d=m-1\quad(f=1),
\]
where these equalities initially concern the order of row 3 in high coordinates. Write
$W_0=[q^d]\Delta w^{\rm H}\ne0$.
The slow annihilator identity gives row 0 variation at R of order at least $\min(d,m)$. Put $u=f-h>0$. With the stripped plane represented over columns $1,2$ as in the high graph, row 0 has been multiplied by $q^u$ times units. Thus its discrepancy has order at least $\min(d,m)+u$, at least $d+2$ when $f\ge3$ (including f=3). Row 3 has been multiplied entrywise by $(B_3/B_1)^u=1+u q+O(q^2)$ and $(B_3/B_2)^u=1+O(q^2)$. Normalize the fast positive spectral scaling to be identically one. At order d the label-2 scaling coefficient $c_2$ is zero when $f\ge3$, and $-W_0$ when $f=2$; its value will not matter for $f=1$ (then $h=0$).

For $r=(1,1)^\top$, the limiting frame rows at labels $+,2,3$ are $(1,0),(1,-1),(1,-1)$, respectively. The leading graph discrepancy in the stripped frame can only appear at label 3 through order d. Hence $(E-I)r=o(q^d)$ by the first two rows, and
\[
              [q^d](\Delta z^{\rm H}+\Delta w^{\rm H})=0.
\]
For $f=1,2$ this also gives $[q^d]\Delta G_0^{\rm H}r=0$: use the annihilator formula, the displayed slow variation, and the fact the limiting unstripped graph on r is $(0,1,1,1)^\top$. In particular the row 0 discrepancy tested against r in the stripped graph is $O(q^{d+2})$ also for these letters.

The low graph of a zero starts with $x^{\rm L}=z^{\rm L}=1+O(q^2)$ by (4) of fast.md, since its scaled input second column starts at order two. Thus the high graph on r starts with entries $O(q^2),1+O(q^2)$ on its two variable rows, by conversion. For the stripped graph these estimates are still valid (the high entry $z^{\rm H}$ has zero constant term). Consequently the spectral rows at 2 and 3 applied to r give
\[
 F_2 r=-2h q+O(q^2),\qquad F_3 r=O(q^2).
\]
Indeed $\sum_i L_{j,i}=1$ for the left rows in fast.md §1, with $L_{2,0}=1+2h q+O(q^2)$ and $L_{3,0}=1+O(q^2)$. The fast positive row, normalized to 1 at color 1, sees only $o(q^{d+1})$ discrepancy on r: its coefficient on 0 has order at worst $-1/2$, that on 3 has order at least two. The same accuracy holds for label 2 by its order-one coefficient on 3. Applying the frame identity at these two rows first gives
\[
                (E-I)r=q^{d+1}(0,-2h c_2)^\top+o(q^{d+1}).
\]
Here $E-I=O(q^d)$ by the leading independent rows; solving first for its product with r avoids any assumption about half-powers at the fast pair. At label 3 it follows that
\[
 -2\big([q^{d+1}](\Delta z^{\rm H}+\Delta w^{\rm H})-u W_0\big)=2h c_2.
\]
In particular, for the row
\[
 (\Delta z^{\rm H},\Delta w^{\rm H})\begin{pmatrix}1&0\\x^{\rm L}&y^{\rm L}\end{pmatrix}
\]
the leading direction is the second coordinate, with first-entry coefficient at the next order divided by the leading second-entry coefficient equal to
\[
                            k=\begin{cases}
                           f-h& f\ge3,\\
                           2&f=2,\\
                           1&f=1 .
                             \end{cases}
\]
Indeed $x^{\rm L}=1+O(q^2)$ and $y^{\rm L}=1+O(q)$. This is the right factor converting high-chart row evaluations to the natural low chart, not a claim about all individual entries of the low graph. It therefore applies directly to the determinant of the pair consisting of the high-chart auxiliary row and the high-chart row 3 variation: multiplying both on the right by this matrix changes the determinant only by the unit $y^{\rm L}$.

## 2. Zero first letter

Here $h=1$. Use the low chart and write $k=m-1$. By fast.md (14),(15), in the stripped graph the first possible discrepancy is at k. The only spectral scaling variation there is $c_2\ne0$ at label 2, and the change of basis is zero to this order. Its leading low-graph second column before stripping is therefore
\[
          [q^{m-2}](\Delta y^{\rm L},\Delta w^{\rm L})
                         =(-c_2,-c_2/2),
\]
while the first column has zero variation through $m-1$: the second column was multiplied by q times units and the first by units, and both small-label rows in (15) are $(0,1)$ at zero. Thus $d=m-2$.

In fact the first column variation at m is $(c_2,c_2/2)$. To see this, both fast scaling coefficients at m also vanish: their stripped inverse row products are $\rho_R Bp_\pm$ and their changes vanish by the slow variation and (1) of fast.md. The fast rows on the first column have no variation at m either, since their coefficients on the variable rows cost at least one q. Thus $(E-I)e_1=o(q^m)$ for $e_1=(1,0)^\top$. The stripped variable first column is $(1-q,1-q)^\top+O(q^2)$ by the ratios $B_1/B_2,B_1/B_3$ and the zero leading letter of R. The label-2 left row, with components in physical color order, is
\[
                 (1+2q,1+2q,-1-7q/2,-q/2)+O(q^2)
\]
by the secular expansion in fast.md §4. Hence $F_2 e_1=-q+O(q^2)$. At order m its first variation is $-[q^m]\Delta x^{\rm L}=-c_2$, and at label 3 the variation is $[q^m](\Delta x^{\rm L}-2\Delta z^{\rm L})=0$, as claimed. Thus the first-entry coefficient two orders later divided by the leading second entry is precisely $-1$ in either row.

## 3. Transversality

For a propagated auxiliary row as in the signed state table of complete.md §2, if starting in $A(1,1)$ and encountering its first zero while still in A, it enters $E(1,0)$. After that, every C has negative slope (first-to-second ratio one order later); every subsequent E has parameter $v\le-2u$, by the table since every subsequent A and F has $v\le-u$. Therefore in §1 a low auxiliary row cannot have the same slope as the graph discrepancy, since the latter is strictly positive. In §2 it cannot have the same second-order slope: E has ratio 0 or at most $-2$, and C has a nonzero first-order term. Other states with nonzero leading first component are already transverse at leading order.
