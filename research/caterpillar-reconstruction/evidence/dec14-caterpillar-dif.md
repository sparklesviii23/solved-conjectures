# Simultaneous residue restrictions at the first corridor disagreement

Use the setup of gauge.md and inventory.md. Assume a first unequal pair \(a<b\) after stripping a common prefix: \(aV\) vs \(bV'\). Write \(\delta=b-a\). The following apply also after reversal, independently.
\[
\begin{array}{ll}
 (i)&3\mid a,\quad a\ge9,\quad a\not\equiv6\pmod9,\quad\delta\ge3.\\
 (ii)&\text{The first positive letter of }V\text{ is at least three.}\\
 (iii)&n=\#\text{ leading zeros of }V:\quad n\equiv-1\pmod3
 \text{ if }a\equiv0\pmod9,\ \ n\equiv0\pmod3\text{ if }a\equiv3\pmod9.\\
 (iv)&\delta\not\equiv1\pmod3\text{ if }a\equiv0\pmod9.
\end{array}
\]
This extends the inventory.md restriction on one join in rays.md (for instance to arbitrary words over 0 through 11). All proofs concern actual diagonal-gauge equivalence and give no unrestricted scalar result. The inventory and pre-stripping argument already ensure \(3\mid a,\ a\ge6\), and both tails contain a positive letter at least six. All charts below have characteristic three.

## 1. The scaled signature

By gauge.md (8)–(10) we have the exact common scaled Q and H. They allow prefix stripping using (9). Write \(w=1/z,\ u=1+z,\ v=1-z,\ j=(1,1)^\top,\ d=(1,-1)^\top\). For \(k\) use the column obtained by swapping the coordinates of \((H-(w,-w))^\top\). Since transposition of \(Q_f\) conjugates by this swap,
\[
 k(\varnothing)=wd,\qquad
 k(fU)=Q_f^{-1}(fj+k(U)),\qquad
 Q_f=\begin{pmatrix}1&1-u^f\\1-v^f&1\end{pmatrix}.
\]
Zero has no effect. Every positive \(Q_f^{-1}\) has order f with invertible leading matrix at \(w=0\); specifically \(Q_1^{-1}=w R+O(w^2)\), \(R(x,y)=(y,-x)\), and \(Q_1^{-1}(j+wd)=wd\). If the initial number of ones after erasing zeros is r and there is a following letter at least two, then
\[
                     k(U)-wd=-w^{r+1}R^r d+O(w^{r+2}).       \tag{1}
\]
With \(x=k(aV)=k(bV')\), \(s=x_1+x_2\), \(L=\operatorname{diag}(u^{-\delta},v^{-\delta})\) we have
\[
             k(V)=L(\delta j+k(V'))+(I-L)sj                 \tag{2}
\]
by the two row formulas for Q. Here \(s=O(w^b)\), and even \(s=O(w^{b+1})\) if \(3\mid b\).

If \(\delta=2\), (2) gives \(k(V)=-w^2j+O(w^3)\), impossible: its initial positive letter must be two, which gives \(+w^2j\). For \(\delta=1\), \(L(j+wd)=wd\); (1),(2) show that r for V equals \(r'+1\) for V' as long as \(r'+2<b\), and at least \(b-1\) otherwise. In particular \(r'=0\) would give \(r=1\) and incompatible signs \(+j\) versus \(-j\) at order two. Thus \(r'\ge1,\ r\ge2,\ [r=2]=[r'=1]\). For \(\delta\ge3\), (2) gives \(k(V)=O(w^4)\), so its initial positive letter is at least three.

## 2. The unscaled chart at q=1

Use \(A_f,N\) of gauge.md §1, \(D=(1,0,0,-1)^\top\), \(Y(U)\) the projective image of D by \(M(U)^{-{\top}}\), so \(Y(fU)\sim A_f^{-1}Y(U)\) and by stripping
\[
                         Y(V)\sim A_a A_b^{-1}Y(V').         \tag{3}
\]
Set \(t=q-1,\ C=-1+t+t^2,\ E=1+t^2\). Normalize \(Y=D+(p+r,p,r,p+r)\). Below we show coordinates (p,r), always \(O(t^2)\) as proved in inventory.md. For verification use the projective diagonal
\[
                   d_f=(t^f q^f,\ q C^f,\ q^2 E^f,\ t^f q^3).
\]
An inverse step divides coordinates by \(d_f\) after subtracting their weighted average with weights \(1/d_f\), then divides the result by half its 0-minus-3 difference. A forward step multiplies by \(d_f\), subtracts the sum from each coordinate, and normalizes the same way.

The inverse of a positive f contracts by \(t^f\) or better: in the weighted average all denominators are units upon using weights \(t^f/d_f\); after multiplying output by \(t^f\) both bright coordinates have this factor, and the dark normalizing coefficient is a unit. Its bright output is \(O(t^{f+1})\), improved to \(O(t^{f+2})\) if \(3\mid f\) by the weighted average. The zero step is an isometry; its \(3^i\)-th power differs from the identity by \(O(t^{3^i})\), since the unnormalized zero step on L starts at I.

For \(\delta\ge3\), the right side of (3) thus agrees with \(A_aD\) modulo \(t^5\): the input to \(A_a\) differs from D by \(O(t^{a+5})\), and dark coefficient has order a. The left side agrees with \(A_0^{-n}D\) modulo \(t^5\), by §1. In the former the paired coordinates are identical,
\[
                 (q^a-q^3)/(q^a+q^3)=(1-a/3)t^3+O(t^5).
\]
Here and below integer division by three precedes reduction. In the latter the pair modulo \(t^5\) is
\[
                       -nt^3 j+\tfrac12 n(n+1)t^4 d.         \tag{4}
\]
This follows directly from the normalized zero step, or by using that it sends a pair g starting at order three to \(g-t^3j+t^4d-tR g+O(t^5)\). Hence \(n\equiv0,-1\) and the displayed restrictions on a,n follow.

For \(\delta=1\) put \(e=[r=2]=[r'=1]\), using the initial-one counts of §1. The paired coordinates of the left side of (3) modulo \(t^5\) are
\[
                    t^2d-t^3d+(n+e)t^4d.                   \tag{5}
\]
On the right side the first coordinate is
\[
                 t^2+(-1-a/3)t^3+(e-1+a/3)t^4\pmod {t^5}.
                                                                    \tag{6}
\]
We detail a short reproduction of the expansions. For Y(V') take the first three positive-letter possibilities starting with 1: up to order three it is \(t^2d+(-d+ej)t^3\). Equivalently evaluate the prescribed inverse steps on D for 11 when \(e=0\) and for 1 when \(e=1\), dropping \(t^4\). Leading zeros have no effect through degree three here, and truncation is justified by contraction. For Y(V), evaluate 111 when \(e=0\) and 11 when \(e=1\) on D; zeros between these ones can be dropped to this order since the first 1 always gives leading \(t^2d\), the inverse zero step leaves its order-three coefficient unchanged, and further ones contract. Then apply n inverse zeros. In (6) a direct short calculation without degrees growing with a is available: put \(U=Y(V')\),
\[
  \eta=\frac{q^{-b}U_0+q^{-3}U_3}{q^{-b}+q^{-3}},\qquad
  X=(q^{-b}(U_0-\eta), t(qC^b)^{-1}(U_1-\eta),
                   t(q^2E^b)^{-1}(U_2-\eta), q^{-3}(U_3-\eta)).
\]
Multiply X by \(\operatorname{diag}(q^a,q C^a,q^2 E^a,q^3)\), project by N and normalize. This is the right side of (3) modulo \(t^5\), since the omitted terms of the weighted average have order at least b. Substitution gives the first component table for \(a/3=0,1,2\), after dropping the leading \(t^2\):
\[
 \begin{array}{c|ccc} &0&1&2\\\hline
  [t^3]&2&1&0\\
  [t^4],e=0&2&0&1\\
  [t^4],e=1&0&1&2
 \end{array}.
\]
Thus \(a/3=0\) and \(n\equiv2\pmod3\).

## 3. A q=0 contradiction

Suppose \(\delta\equiv1\pmod3,\ n\ge2\) and \(a\ge9\). Normalize V's vector L by \(L_2-L_3=1\). By gauge.md (7), since the two first letters are zero, both L and the normalized image of L by \(A_0\) start with \(D'=(0,0,-1,1)^\top\). The exact first zero step in (7) gives
\[
                    L_0=q^2+O(q^3),\quad
                    L_1=q+O(q^2),\quad
                    A_0L=-q^2D'+O(q^3).
\]
By (3) the vector \(Y(V')\) is proportional to
\[
 W=N\operatorname{diag}(B_i^\delta)(L-\theta\mathbf1),
 \qquad \theta=u_a^\top L=L_0+O(q^{a-3}).
\]
Put \(S=\sum q^i\), \(h=N(q^i)_i\). Through the orders needed, replacing \(\operatorname{diag}(B_i^\delta)\) by \(\operatorname{diag}(B_i)\) yields
\[
                     W=(SI-A_0)L+\theta h+\mathrm{error}.
\]
Indeed the modification at coordinate zero costs \(O(q^{a-3})\); at 1 it costs \(O(q^7)\), and at 2,3 the leading modification is a common constant times \(q^3 D'\). The sum of the modifications is \(O(q^4)\), so the error after applying \(A_0\) is \(O(q^4)\). Now \(W\) starts with \(D'\), and
\[
 A_0 h=q(1,1,-1,-1)^\top+O(q^2),\qquad
     A_0 W=(SI-A_0)A_0L+q^3(1,1,-1,-1)^\top+O(q^4).
\]
The vector \(A_0^2 L\) is \(O(q^4)\), since both letters are zero. Therefore \(A_0 W\) starts at \(-q^2D'\), and its zeroth component at degree three is \(+1\). Since V' starts on \(D'\) and \(W_0=O(q^2)\), V' must start with letter zero by gauge.md §2. Its remaining input vector, the normalization of \(A_0 W\), must consequently be a true suffix on \(D'\) with zeroth component \(-q+O(q^2)\). This is impossible: for every such suffix that component is \(q^{2-f}(1+O(q))\) for first letter \(f=0,1\), by the inverse formula of gauge.md and the fact \(v_0-v_3\) starts at \(-1\) after normalizing \(v_2-v_3=1\) on each line in (7). This excludes all \(\delta=1\), and all \(\delta\equiv1\) when \(a\) is divisible by nine.
