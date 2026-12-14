# Odd separations and the missing binary contact case

For Bingham et al., arXiv:2610.31785v1, Conjectures 6.1–6.2. Partial result using just \(F=P_T(q,1)\). See dec14-caterpillar-binary.md §2 for the mod-nine contact signature used in the last step. The companion file dec14-caterpillar-odd.py checks the transfer formulas independently; no numerical test is required for the proof.

**Theorem.** Consider caterpillars with zero or one pendant leaf at each nonleaf-spine site. The two outer sites both have a leaf. Within the class whose successive pendant-bearing site separations all lie in \(\{1,b\}\), for any fixed **odd** \(b\ge3\), the scalar F determines the tree up to isomorphism. There is no restriction on the number or arrangement of either type of separation. Neither a bound on the order nor a comparison against arbitrary rivals is asserted.

The main identity applies to **arbitrary odd separations**, without fixing an alphabet. For consecutive pendant-bearing sites at distances \(d_1,\ldots,d_k\), put \(a_j=(d_j+1)/2\). Then F determines
\[
                  E=\sum_{i,j=1}^k a_i a_j(-1/3)^{|i-j|}.
\]

## 1. Second coefficient at minus one

Take colors \(c=0,1,2,3\), \(x_c=q^c\), diagonal \(D=\mathrm{diag}(x)\), \(A=\mathbf1 x^\top-D,\ B=(\sum x_c)I-D\). In the canonical path transfer a spine edge uses A and a leaf uses B. Count the letters in the order of application, starting on the right column \(\mathbf1\) and proceeding through successive sites of the path. Append a final A to simplify notation. This gives the length-n word
\[
              L=B^{\ell_1} A B^{\ell_2} A\cdots B^{\ell_m} A,
\]
where \(\ell_i\) are the pendant counts. The final output F equals four thirds of the constant component of the resulting vector (the mean of its four coordinates), since \(\mathbf1^\top A=3x^\top\).

Set \(q=-\exp(2z)\), \(r=\tanh z,\ s=\tanh(2z)=2r/(1+r^2)\). Divide each x by \(\exp(3z)\cosh z\cosh(2z)\); the scalar F scales by its inverse nth power. The new x has the exact form
\[
          x=(u-r)(1+s v),\quad u_c=(-1)^c,\quad
          v_0=v_1=-1,\quad v_2=v_3=1,
\]
with pointwise multiplication. Use the orthogonal basis \(1,u,v,uv\); the last two have their v-bit on. The sum of the scaled x is \(-4r\). Write \(t=-3\) locally (unrelated to the color-usage variable). For n even put
\[
 P=\{j<n:j\text{ even}, L_j=A\},\quad
 Q=\{j:j\text{ odd}, L_j=A\},\quad N=|P|.
\]
The scaled F divided by four has constant coefficient \(-t^N\) and coefficient of \(r^2\) equal to \(-K\), where
\[
 K=\sum_{1\le i<j\le n}
 t^{N-|P\cap[i,j)|}
 \left(4+t^{|Q\cap[i,j)|+[L_i=B]+[L_j=B]}\right).                       \tag{1}
\]

Indeed \(A=(\mathbf1\mathbf1^\top-I)D,\ B=-D-4rI\). At zeroth order, every letter flips the u-bit, with multiplier \(-1\), and an additional t precisely on A steps landing in the constant state. Starting at 1, these steps are P and the last A, and the final projection onto constants is \(3x^\top/4\), so the scaled F divided by four is that constant coefficient divided by three. Thus the baseline is \(t^{N+1}/3=-t^N\).

At order two a contributing path has either two v-bit flips and ordinary u-bit flips throughout, or two holds of the u-bit and no v-bit flips. A single mixed \(rs\)-event cannot return to the constant state. In the first case the two v-flips supply \(s^2=4r^2+O(r^4)\); the t bonuses at even A positions in \([i,j)\) disappear because the v-bit is on there. In the second case, holds at i,j cost \((-r)^2\) against the base \((-1)^n\), and reverse the u phase on \([i,j)\). Thus each even A bonus there is replaced by the odd A bonuses. A B-step hold has actual coefficient \(-3r=t r\), so each such hold adds one t as indicated. This proves (1) for every even-order word, not just the binary case.

## 2. Compression for odd gaps

When all gaps \(d_j\) are odd, L is a concatenation of H pairs \((L_{2p-1},A)\), beginning and ending with \((B,A)\), with \(H=n/2=1+\sum a_j\). Indeed between two marked sites there are \(d_j-1\) unmarked sites, an even number. The distances between BA pairs in pair indices are \(a_j\). Thus all even positions are A, \(N=H-1\), and the part of (1) with factor 4 is known a priori.

Let \(s_p=[L_{2p-1}=B]\), \(S_p=\sum_{h\le p}s_h\), and \(F_i=|P\cap[1,i)|-|Q\cap[1,i)|\). Then
\(F_{2p-1}=S_{p-1},\ F_{2p}=S_p-1\).
The remaining term for \(i<j\) in (1) is
\[
              t^{N+F_i-F_j+[L_i=B]+[L_j=B]} .
\]
For two positions in the same pair it equals \(t^{N+1}\). For positions in separate pairs \(p<q\) summing the two choices of i gives \((1+t^{-1})t^{S_p}\), and summing the two choices of j gives \((1+t)t^{-S_{q-1}}\), in addition to \(t^N\). The light part of K therefore is
\[
        Ht^H+(1+t)^2 t^{H-2} \sum_{p<q}t^{S_p-S_{q-1}} .
\]
On pair indices \(p=1,\ldots,H-1\), the step function \(S_p\) takes successive values \(1,\ldots,k\) for lengths \(a_1,\ldots,a_k\). Putting \(j=q-1\) gives
\[
 \sum_{p<q}t^{S_p-S_{q-1}}
 =\sum_i\binom{a_i+1}{2}+\sum_{i<j}a_i a_j t^{i-j}
 =\tfrac12(E+H-1).
\]
This proves the general compression identity.

## 3. Binary odd alphabet

The number of sites and leaves (hence k) is known by the content rule in dec14-caterpillar-five.md §1. By the mod-nine result of dec14-caterpillar-binary.md §2 we know
\([d_i=1]+[d_{k+1-i}=1]\) for each i. For \(d_i\in\{1,b\}\) this gives \(a_i+a_{k+1-i}\).

Write \(P_0(X)=\sum_{i=1}^k a_i X^{i-1}\), \(P_0^*=X^{k-1}P_0(1/X)\). The known energy E determines \(P_0(-3)P_0^*(-3)\) modulo \(3^k\): at degrees \(0\le j<k-1\) the product has coefficients \(\sum_{i=1}^{j+1}a_i a_{k-j+i-1}\), the autocorrelations at positive distances \(k-1-j\), while its central coefficient is \(\sum a_i^2\), also known from the binary counts. Equivalently, at \(X=-3\) take
\[
    X^{k-1}(E+\sum a_i^2)/2 \pmod {3^k}.
\]
Together with the symmetric sums the residue argument must account for divisibility of \(b-1\), so we give the exact divided version next.

Let \(h=(b-1)/2\ne0,\ z_i=(a_i-1)/h\in\{0,1\}\). Subtract from E the terms independent of z or linear in z, all determined by the paired sums since the row sums of the distance kernel are symmetric. Divide exactly by \(h^2\). This gives the same energy for the binary vector z, and hence its polynomial \(Z=\sum z_i X^{i-1}\) satisfies the analogous product congruence modulo \(3^k\). The symmetric coefficients \(z_i+z_{k+1-i}\) are known.

For clarity on the precision needed for orientation, suppose two such words z and w agree on these data. The product difference is
\[
 Z Z^* - W W^* = (Z-W)(W^*-Z)
\]
since \(Z+Z^*=W+W^*\). If neither factor is zero, its first nonzero coefficient from degree zero has magnitude one; the 3-adic valuation of its evaluation at \(-3\) is exactly that index. Each factor is antisymmetric by the known paired sums, so its first index is at most \(\lfloor(k-2)/2\rfloor\). Their product cannot vanish modulo \(3^k\). This proves equality up to reversal, including \(k=1\) trivially. No coefficientwise inference from a single base-three evaluation has been assumed.
