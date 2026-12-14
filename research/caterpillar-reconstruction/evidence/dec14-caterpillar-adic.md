# The cube-root congruence forces a large power of three in a disagreement

For Bingham et al. Conjecture 6.1, continuing gauge.md, inventory.md,
dif.md, gomega.md. This is an inverse for a diagonal-gauge corridor,
not yet an unrestricted scalar theorem. Suppose the first mismatch is
\[
                         U a V,\qquad U b V',\qquad 0<a<b.
\]
Use \(L=\sum_{f\in U} f,\ \delta=b-a\). In our application \(a\ge9\);
there is no assumption on L (when \(L=0\), gomega.md §2's final case
applies directly, the first positive being the first mismatch).
Then
\[
           3^{\nu_3(\delta)}\ge a,\qquad\text{in particular } b\ge2a.
                                                            \tag{1}
\]
The analogous statement holds from the other end. Thus one may use in
rays.md §6 an arbitrary joining word whose inventory has no two values
\(a<b,\ a\ge9,\ a\equiv0,3\pmod9\) satisfying (1). In particular all
letters through 17 are allowed. We prove a stronger version involving
common letters after the mismatch in §4.

## 1. A two-parameter integral ring

Use the local ring
\[
 \mathcal R=\mathbb Z_3[[H]][e]\big/(e^2-He+3(1+e)),\qquad q=1+e .
\]
It is free on \(1,e\) over \(\mathbb Z_3[[H]]\), complete at its
maximal ideal \((e,H)\) with residue \(\mathbb F_3\). Reduction
modulo H is the domain \(\mathbb Z_3[\omega]\) where q becomes a
primitive cube root. In particular 3 is nonzero modulo H.
After embedding in \(\mathbb Q_3(\omega)[[H]]\) by taking the
branch \(q(0)=\omega\), the H-order of an element of \(\mathcal R\)
is unchanged: its first nonzero coefficient on the basis \(1,e\)
evaluates to a nonzero element since \(1,\omega-1\) are independent
over \(\mathbb Q_3\). In particular, \(O(H^k)\) identities obtained
on the characteristic-zero branch for integral elements give
divisibility by \(H^k\) in the integral ring. The relations
\[
       1+q+q^2=eH,\quad
       (B_i/e)_{i=0}^3=(qH,\ H+q+q^2,\ H+q^2,\ H)
\]
follow directly for the original unscaled B of gomega.md.

Use the projectively rescaled transfer \(-T_f/e^f=(I-J)D_f\),
where \(J=\mathbf1\mathbf1^\top\) and the diagonal entries of \(D_f\)
are \(d_i=q^i(B_i/e)^f\). Put
\[
 s_f=(q^{-f},H^f/d_1,H^f/d_2,q^{-3})^\top.
\]
Thus \(D_f^{-1}\mathbf1=H^{-f}s_f\). Its coordinate sum is a
unit: its residue is 2 for \(f>0\) and 1 for \(f=0\).

## 2. An integral inverse covector

Take a left eigenrow \(\rho\) of the phase t on the right of the
corridor. It can be normalized by \(\sum\rho_i=1\) and chosen with
\(\rho\equiv\mathbf1^\top\pmod3\). Indeed, with \(d_i\) taken for t,
write
\[
               \rho_i=d_i/(d_i-H^t\mu).
\]
Summing to one is the secular equation. Near \(\mu=0\) it is
integral: the fractions are \(1/(1-\mu s_{t,i})\). The sum minus
one at zero is 3 and its derivative there is a unit, so the lifted
root is in \(3\mathcal R\). These rows correspond on the
characteristic-zero branch to an allowed eigenline; changing its
normalization does not alter a diagonal gauge.

For a word W let \(\rho(W)\) denote the preceding terminal row
multiplied by the inverse transfer of W, again normalized by
coordinate sum one. Let \(x(W)\) be the column with
\(\rho(W)^\top=\mathbf1-3x(W)\). Then
\[
 x(fW)=
 \frac{s_f\odot(\mathbf1-3x(W))}{s_f^\top(\mathbf1-3x(W))},       \tag{2}
\]
where the numerator uses termwise multiplication. This follows
using the inverse \(I-J/3\) of \(I-J\), and all denominators are
units. In particular \(x(W)\in\mathcal R^4\).

By gomega.md, the left physical gauge in the eigenbasis comparison is
a scalar times \(I+O(H^{L+a-1})\); the parameter there is \(eH\)
with e a unit on the characteristic-zero H-adic branch. The right
gauge contributes only a scalar on the chosen eigenrow. Therefore
\[
                     x(UaV)-x(UbV')\in H^{L+a-1}\mathcal R^4.
\]
Here division by 3 and projective normalizations were harmless in
the characteristic-zero field and §1 transfers the order back.

A common letter f can be removed with loss at most f in H-order.
Indeed (2) says that applying the diagonal inverse of \(s_f\)
to \(x(fW)\) and normalizing to sum one gives
\(\mathbf1-3x(W)\); the inverse has poles of order at most f and
the sum after applying it is a unit. Division by 3 loses no H-order.
Thus
\[
                            x(aV)\equiv x(bV') \pmod{H^{a-1}}.  \tag{3}
\]

## 3. The congruence

Write \(R(W)=(1-3x_0(W))/(1-3x_3(W))\). Coordinate ratios 0 over 3
in (2),(3), with all factors units, give
\[
                          q^\delta\equiv R(V')/R(V)
                                                  \pmod{H^{a-1}}. \tag{4}
\]
Reduce modulo 3. The right side is one, while \(e^2=eH\). If
\(s=3^{\nu_3(\delta)}\), then
\[
                         q^\delta-1\equiv
                (\delta/s)eH^{s-1}+O(H^s)\pmod3.
\]
On the basis \(1,e\) this implies \(s\ge a\), as claimed.

## 4. A second common block

Suppose V and V' share their first l letters. By (2) each common
letter contracts differences by 3, so the right side in (4) is one
modulo \(3^{l+1}\). Put \(d=\lfloor\log_3(a-1)\rfloor\). Then
\[
                  \nu_3(\delta)\ge d+l+1.                      \tag{5}
\]
To see this, in the finite free \(\mathbb Z_3\)-algebra
\(A=\mathcal R/(H^{a-1})\) the order of q modulo 3 is \(3^{d+1}\)
by the calculation above. Moreover \(q^{3^{d+1}}-1\) has exact
3-adic valuation one in A. Indeed, expand \((1+e)^{3^{d+1}}\)
modulo nine: the only surviving positive powers have exponents
\(3^d,2\cdot3^d,3^{d+1}\), with coefficients of valuations
\(1,1,0\) respectively. The first contributes a nonzero multiple
of \(3eH^{3^d-1}\); the second has strictly higher H-order modulo
nine. For the last, successive use of \(e^2=eH-3(1+e)\) shows that
\(e^j\) modulo nine, for \(j\ge3\), has H-order at least \(j-3\),
again strictly higher here since \(d\ge1\). Thus no cancellation
is possible. Once a unit has form \(1+3^k u\) with \(k\ge1\)
and u nonzero modulo 3, cubing increases this valuation by exactly
one and a prime-to-three power preserves it. This proves (5).
