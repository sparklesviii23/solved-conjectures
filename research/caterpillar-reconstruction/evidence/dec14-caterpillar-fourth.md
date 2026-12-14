# Fourth-order identities and extra low-distance digits

For Bingham et al. Conjecture 6.1, arXiv:2610.31785v1. These are necessary conditions, not a full reconstruction. They are uniform in leaf counts and number of nonleaf sites. The stationary transfer used here was suggested by the cooperating fifth lane. All formulas below concern exact rational evaluations, with no floating-point test.

## 1. Data

Write \(b_i=\deg(v_i)-1\ge1\) for canonical nonleaf-spine positions \(i=0,\ldots,M\), and set \(s=\sum b_i=n-2\). Form the nondecreasing list \(x_1,\ldots,x_s\) by repeating each position \(i\) exactly \(b_i\) times. For \(p=2,3\) and \(i<l\) put
\[
 T=-p,\quad d=x_l-x_i,\quad \delta_p=l-i-1-(p+1)d,
 \qquad J_{il}(T)=\sum_{i<j<k<l}T^{x_k-x_j},\quad
 H(t)=\sum_{i<l}t^{x_l-x_i}.
\]
The full polynomial with color usage determines \(M,n,H(-1/3),H(-1/2)\) by the earlier content and distance arguments. In fact \(H(t)\) differs from the degree-two-and-higher pair-distance generating function divided by \(t^2\) by the constant \(s\), since \(\sum\binom{b_i+1}2=\sum\binom{b_i}2+s\).

**Fourth-order data.** The polynomial also determines
\[
 \sum_{i<l}(-1/3)^d
 [8\delta_3^2-12\delta_3+104d+25J_{il}(-3)], \tag{1}
\]
\[
 \sum_{i<l}(-1/2)^d
 [29\delta_2^2+(10n-29)\delta_2+174d+116J_{il}(-2)]. \tag{2}
\]
Equation (1) requires only the four-color sum at \(t=1\).

**Extra digits.** Suppose two candidates agree on the first and last \(a\) entries of their b-words, \(1\le a\le M\). If the endpoint entries are prime to 3, equality of their four-color sums forces
\[
 H(-3)\equiv H'(-3)\pmod{3^a}.
\]
If the endpoints are odd, equality of the full data forces
\[
 H(-2)\equiv H'(-2)\pmod{2^{a-1}}.
\]
Thus, putting \(P(t)=\sum b_i t^i,\ P^*(t)=t^M P(1/t)\), the difference of \(PP^*\) at \(-3\) is divisible by \(3^{M+a}\) and at \(-2\) by \(2^{M+a-1}\), with the stated respective hypotheses. This uses \(P(t)P^*(t)=t^M(s+H(t)+H(1/t))\). In particular these are additional low-distance constraints beyond the distance evaluations at the two reciprocals.

## 2. Derivation of the fourth coefficients

Take a palette of size \(p+1\), centered labels \(c_j\) summing to zero, set \(X_j=\exp(p c_j z),\,S=\sum X_j,\, W_j=S-X_j\), and put
\[
 Z=\sum X_jW_j,\quad \pi_j=X_jW_j/Z,\quad \mu=\sum\pi_j W_j.
\]
Use \(W\) for the diagonal matrix as well. With \(D=\operatorname{diag}(X_j)\) the proper-color transition \(Q=W^{-1}(\mathbf1 X^{\mathsf T}-D)\) is stochastic and reversible with respect to \(\pi\). The palette transfer divided by \(Z\mu^s\) is the expectation of \(\prod_i(W_{c(i)}/\mu)^{b_i}\) on this stationary path, where \(c(i)\) denotes the random color at site \(i\). Indeed the initial and transition denominators leave exponents \(b_i-1+[i=0]+[i=M]\) on W, exactly the leaf counts.

Work in the symmetric bilinear form \(\langle f,g\rangle=\sum\pi_j f_jg_j\), with \(N\) the orthogonal projector onto the centered space. Let \(V=W/\mu,\ u=V\mathbf1-\mathbf1=O(z),\ G=NVN,\ K=NQN\), restricting the latter two to that space. There
\[
 G(I-K)=(S/\mu)I,\qquad K=I-(S/\mu)G^{-1},
\]
by multiplying \(W(I-Q)=SI-\mathbf1 X^{\mathsf T}\) and projecting. Expand the product over the \(s\) individual atoms \(V\), separated by \(Q^{x_{j+1}-x_j}\), projecting onto the constant direction or its complement in each gap. A centered excursion from atom i through atom l, \(i<l\), contributes
\[
 E_{il}=\langle u, G^{l-i-1}K^d u\rangle
\]
since \(G,K\) commute. Thus the normalized scalar through order four is
\(1+\sum E_{il}+\sum_{i<j<k<l}E_{ij}E_{kl}\); all higher products vanish to order at least six.

Write \(v=\overline{c^2},m_3=\overline{c^3}, m_4=\overline{c^4},\gamma=m_4-v^2\), bars denoting uniform averages, and \(Y=G-I=O(z)\). Direct expansion gives
\[
 \begin{split}
 \pi_j&=(1+(p-1)c_jz+O(z^2))/(p+1),\\
 u_j&=-c_j z+\left[-\tfrac p2(c_j^2-v)+(p-1)v\right]z^2+O(z^3),\\
 S/\mu&=\tfrac{p+1}p(1+(p-1)v z^2+O(z^3)),\\
 \langle u,Yu\rangle&=\sum_j\pi_j u_j^3
 =-m_3 z^3+\left[-(5p/2-1)\gamma+2(p-1)v^2\right]z^4+O(z^5),\\
 \langle u,Y^2u\rangle&=\gamma z^4+O(z^5).
 \end{split}
\]
For the last line \(Yu=N(u^2)\). With \(\theta=-1/p\), the operator \(K/\theta\) is
\[
 I-(p+1)Y+(p+1)Y^2+(p^2-1)v z^2 I+O(z^3).
\]
Consequently, writing \(\delta=\delta_p\),
\[
 \theta^{-d}E_{il}=\langle u,u\rangle
 +\delta\langle u,Yu\rangle
 +\left(\binom{\delta}{2}-\tfrac12 p(p+1)d\right)\langle u,Y^2u\rangle
 +(p^2-1)d\,v^2 z^4+O(z^5).
\]
The first term sums to the known \(\langle u,u\rangle H(\theta)\). The two-excursion contribution at fourth order is \(\sum_{i<l}\theta^d v^2J_{il}(-p)\). For four colors take centered doubled labels \((-3,-1,1,3)\) by changing the substitution to \(q=e^{6z}\) then recentering with the known order. Thus \(v=5,\gamma=16,m_3=0\), giving (1).

For triples take each \(J\subset\{0,1,2,3\}\) of size 3, with average \(\alpha_J\), and use \(c_j=j-\alpha_J\). Individual palette polynomials are **not assumed known**. Rather, at \(q=e^{2z}\) the summed triple scalar weights the displayed normalized expectations by \(e^{2n\alpha_J z}Z_J\mu_J^s\). Divide by their common constant \(6\cdot 2^s\); their linear coefficients are \(2n\alpha_J\). Thus the cubic term \(-m_{3,J}\delta\) gives the additional fourth-order term \(-2n\alpha_J m_{3,J}\delta\). All remaining contributions from the weights depend only on known data, including \(H(-1/2)\). For every triple \(\gamma=v^2/2\), so before the additional term the fourth expression is \(v^2(\delta^2-\delta+6d+4J_{il}(-2))/4\). Now
\(\sum_J v_J^2=464/81,\ \sum_J\alpha_Jm_{3,J}=-20/81\). Multiplying by \(81/4\) gives exactly (2).

## 3. Low-distance congruences

Multiply (1) or (2) by \((-p)^M\); for (2) also divide the bracket by 2, which preserves integrality since \(\delta^2-\delta\) is even. Modulo \(p^a\) only pairs \(i,l\) with
\(x_i+(M-x_l)<a\) contribute. These pairs and their \(d,\delta\) are identical for both candidates, by the two agreed ends and the total number of atoms. To compute \(J_{il}(T)\), start with \(H(T)\) and throw out pairs \(j,k\) with \(j\le i\) or \(k\ge l\). After multiplication by \(T^{M-d}\), a discarded pair with \(j\le i\) can only contribute if \(x_k<a\), since \(x_i-x_j\ge0\); likewise a discarded pair with \(k\ge l\) can only contribute if \(M-x_j<a\). All such corrections therefore agree. The difference reduces to
\[
 0\equiv c_p(H(T)-H'(T))
       \sum_{i<l}T^{M-x_l+x_i}\pmod{p^a},
 \qquad c_3=25,\quad c_2=58 .
\]
The sum is \(b_0 b_M\bmod p\), proving the claim.

## 4. Direct replay

The companion dec14-caterpillar-fourth.py evaluates truncated exponential transfers over rational numbers for all **120** positive b-words of lengths one through four with entries at most three. It checks both expressions against their predicted values. The checks are sanity tests only; the proofs are uniform.
