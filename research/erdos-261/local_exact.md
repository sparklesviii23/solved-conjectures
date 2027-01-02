# All starting congruences and terminal binary words occur together

**Theorem.** Fix any positive integer $Q$, residue $n_0\pmod Q$, integer $h\ge1$, odd residue $q_0\pmod{2^h}$, and nonempty open interval $I\subset(0,1)$. There are infinitely many exact finite representations in Erdős 261(ii) with
$$
 n\equiv n_0\pmod Q,\qquad \{\log_2 n\}\in I,\qquad q\equiv q_0\pmod{2^h}.
$$
Here $s=H-n\ge h$ is the span and bit $i$ of $q$ chooses the index $H-i$. In particular both odd and even starting classes are allowed. The interval can force any finite leading binary word of $n$ beginning in 1. We can keep the number of omissions fixed within the family. For all sufficiently large $X$ this gives at least $c\log X$ distinct starts through $X$ for a constant $c>0$ depending on the data.

This extends the [earlier prescribed-digit theorem](prescribed.md). In this proof the start varies and $s-\log_2 n$ is bounded in each family. No fixed prescribed start is guaranteed.

## 1. A template with a free length

Define $D(x)=\sum i2^i e_i(x)$ for the binary digits of $x\ge0$. As in [the complement identity](carries.md), it suffices to find odd $d$ and $s$ with
$$
 H=\frac{2^{s+1}-2+D(d)}d\in\mathbb Z,\qquad
 n=H-s,\quad q=2^s-d. \tag{1}
$$
For fixed $d$ and sufficiently large $s$ we have $0<q<2^s$, $n\ge2$ and $Hq-D(q)=n2^s$. No individual term with index above such an $n$ can have weight $n2^{-n}$, so at least two terms are present. The omissions are the set bits of $d-1$.

Increase $h$ to at least 3, using any odd lift if needed. Let $A=\max(3,Q)$, $F=\operatorname{lcm}(1,\ldots,A)$ and $\epsilon\in\{0,1\}$ be the parity of $n_0$. When $Q$ is odd either parity may be specified by first replacing $Q$ by $2Q$ and lifting the desired class. Choose $e=1$ if $q_0\equiv\pm1\pmod 8$, and $e=3$ otherwise.

We will construct a positive integer $W$ with the following properties:
* $W$ and the multiplicative order of 2 modulo $W$ have no prime factors $\le A$.
* $eW\equiv q_0\pmod{2^h}$ and $\{-\log_2(eW)\}$ is in the interior of $I$, away from its endpoints.
* For $e=3$ we additionally have $W\equiv(-1)^{\epsilon+1}\pmod 3$ and $D(3W)\equiv 2-2\epsilon\pmod3$.

Take an arbitrarily large positive multiple $v_0$ of that order coprime to $F$. Put
$$
 P=(2^{v_0}-1)/W,\quad v=v_0P,\quad Y=2^v-1,
 \quad B=Y/P,\quad d=eBY=eY^2/P.
$$
Here $P$ divides $Y$ since $v_0\mid v$. Every prime factor of $2^{v_0}-1$ exceeds $A$, since the order of 2 modulo such a factor is a nontrivial divisor of $v_0$. The same holds for $Y$ since $v$ is coprime to $F$. Thus $P,v,B,Y$ are all coprime to $F$, and in particular are odd. Take $v_0$ so large that $P>e$ and $v_0\ge h$.

Write $Z=2^v$ and $R_k(X)=1+X+\cdots+X^{k-1}$. The two $v$-bit blocks of $d=2^v(eB-1)+(2^v-eB)$ are complementary. Since $eB$ is odd,
$$
 D(d)=Y(D(eB)-2)+veB 2^v.
$$
Thus for $s=vk$, equation (1) becomes
$$
 H=\frac{2R_k(Z)+D(eB)-2+e v_0 Z}{eB}. \tag{2}
$$
As $Z\equiv1\pmod B$, integrality modulo $B$ imposes just one residue class on $k\bmod B$.

When $e=3$, $B=W R_P(2^{v_0})$. The $P$ copies of $3W$ in $3B$ are disjoint since $P>3$. Each positional shift contributes a multiple of 3 to the extra digit weight. Since $v_0$ and $P$ are odd, $R_P(2^{v_0})\equiv1\pmod3$, and therefore
$$
 D(3B)\equiv D(3W)\pmod3.
$$
Also $Z\equiv-1\pmod3$. For $k\equiv\epsilon\pmod 2$ the numerator of (2) is congruent to $2\epsilon+D(3W)-2\equiv0\pmod3$. Thus the extra factor of 3 in (2) imposes no further restriction.

## 2. Choosing the starting class, including the prime 3

For the fixed $d$ consider the rational number
$$
 G(s)=(2^{s+1}-2+D(d))/d-s.
$$
We will make it integral using (2). In the meantime all congruences on $G$ are taken with denominators coprime to their respective moduli, cancelling the factor 3 first when needed. For $e=3$ and $s\equiv\epsilon\pmod2$ the numerator $2^{s+1}-2+D(d)$ is divisible by 3. This follows directly by reduction, since $Y\equiv1$, $D(3B)\equiv 2-2\epsilon$ and $v e B 2^v\equiv0$ modulo 3.

We claim that one class of $s$ modulo $F$ satisfies $G(s)\equiv n_0\pmod F$ for all large enough representatives. Modulo 2 this is $s\equiv\epsilon$ since $d$ is odd and $D(d)$ is even. Lift from 2 to $F$ one prime factor at a time in increasing order with multiplicities. At a step from $U$ to $lU$ with $l^j\parallel lU$ we replace $s$ by $s+\Delta$, $\Delta=iU$, $0\le i<l$.

If $l\nmid d$, the change in $G$ modulo $l^j$ is $-\Delta$. Indeed for $l=2$ the high power vanishes and for odd $l$ we have $(l-1)l^{j-1}\mid U$. Thus there is exactly one lift.

The only remaining case is $l=e=3$. Write $d=3d_1$ with $3\nmid d_1$. Since $2\cdot3^{j-1}\mid\Delta$, binomial expansion gives
$$
 2^\Delta-1=4^{\Delta/2}-1\equiv 3\Delta/2\pmod {3^{j+1}}.
$$
For an exponent $r\ge2$ the term $3^r\binom{\Delta/2}{r}$ has valuation at least $r+j-1-\nu_3(r)\ge j+1$ when nonzero. Hence
$$
 G(s+\Delta)-G(s)\equiv \Delta(2^s/d_1-1)\pmod{3^j}. \tag{3}
$$
Here $d_1=Y^2/P\equiv W\pmod3$ since $v_0,v$ are odd. The coefficient in (3) is nonzero modulo 3 by the choice $W\equiv(-1)^{\epsilon+1}$. This gives exactly one lift here as well. All earlier prime powers are preserved by the same arguments with the earlier moduli. They also show that the final class works for all sufficiently large representatives.

Finally impose this class on $s=vk$. Since $v$ and $B$ are coprime to $F$, this gives a class of $k$ modulo $F$ compatible by the Chinese remainder theorem with the class modulo $B$ in (2). This yields an infinite progression of $k$ giving exact integers $n\equiv n_0\pmod Q$.

## 3. The outer digits and a construction of $W$

For $s\ge h$ the resulting words satisfy
$$
 q\equiv -d\equiv-e/P\equiv eW\pmod {2^h},
$$
using $PW=2^{v_0}-1$. Taking $k$ large with $v_0$ fixed gives
$$
 \log_2 n=s+1-2v+v_0-\log_2(eW)
       +\log_2(1-2^{-v_0})-2\log_2(1-2^{-v})+o(1).
$$
The last two logarithms can be made arbitrarily small by first choosing $v_0$ large. Thus the desired fractional part is obtained for all sufficiently large $k$ in the progression. The displayed formula also proves the counting assertion.

It remains to construct $W$. Write $P_A$ for the product of odd primes up to $A$. By [Dirichlet's theorem on primes in arithmetic progressions](https://math.mit.edu/classes/18.785/2021fa/LectureNotes18.pdf), choose primes $p,w>A$ satisfying
$$
 p\equiv7\pmod{16},\qquad w\equiv -1\pmod{2^h},
 \qquad p\equiv w\equiv-1\pmod {P_A}.
$$
We take distinct primes. The classes are reduced by the Chinese remainder theorem. Both primes are 7 modulo 8, so 2 is a quadratic residue by the supplementary law for 2. Thus the order of 2 modulo each prime divides half its predecessor, an odd integer with no prime factors $\le A$. Orders at higher prime powers can gain only factors of the prime itself. This last assertion follows by taking successive prime powers of a unit congruent to 1 modulo that prime and applying the binomial theorem.

The powers of $-p$ generate every class 1 modulo 8 among the units modulo $2^h$. Indeed $\nu_2((-p)^{2^i}-1)=3+i$ by repeated squaring, giving order $2^{h-3}$, exactly the size of that subgroup. Since $q_0/e\equiv\pm1\pmod8$, take an infinite progression of $t\ge1$ with fixed parity and
$$
 p^t\equiv\pm q_0/e\pmod {2^h}.
$$
Choose $\xi\in\{0,1\}$ so that $W_0=p^t w^\xi$ has the required residue modulo 3 when $e=3$, possible since $p,w\equiv-1\pmod3$. This retains the desired binary class up to sign. Take $t$ arbitrarily large along the progression so that $\{-\log_2(eW_0)\}$ is in the middle third of $I$, using irrationality of $\log_2 p$ and density of irrational rotations.

We may now multiply the current $W'$ by $2^a-1$ for an arbitrarily large prime $a>A$, with $2^a>eW'$. This keeps the condition on large prime factors and orders. Each prime factor of $2^a-1$ has order $a$ and exceeds $a$. The multiplication preserves the residue modulo 3, reverses the sign modulo $2^h$ for $a\ge h$, and changes the fractional logarithm by as little as desired. When $e=3$ we have exactly
$$
 D(3W'(2^a-1))=(2^a-1)(D(3W')-2)+3aW'2^a
                 \equiv D(3W')-2\pmod3.
$$
Thus the parity of the number of multiplications fixes the required sign and its class modulo 3 fixes the digit sum. Take 0 through 5 such multiplications as specified by the Chinese remainder theorem, each with a sufficiently large exponent. The resulting $W$ has all three properties in Section 1. This closes the proof.

## 4. What all fixed binary congruences can detect

For any $h\ge1$ the residues of $(n,H,q)$ modulo $2^h$ from exact solutions of span at least $h$ are precisely
$$
 \left\{(b,D(x)x^{-1},x): b\bmod 2^h,\ x\bmod 2^h\text{ odd}\right\}. \tag{4}
$$
Necessity follows by reducing $Hq-D(q)=n2^s$. Sufficiency follows from the theorem with $Q=2^h$. Thus the only constraint at fixed binary precision is the terminal equation itself. Equation (4) includes no assertion about the actual sizes of $n,H,q$.

In particular, given **any** starting integer $n_*$, one can take exact solutions with $n\equiv n_*\pmod{2^b}$ and any prescribed finite leading digits, for arbitrarily large $b$. All the constructed starts can be taken larger than $n_*$. Such convergence in the binary congruences cannot be substituted for exact equality of the starting integers.
