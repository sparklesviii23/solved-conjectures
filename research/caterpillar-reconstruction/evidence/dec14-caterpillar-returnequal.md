# Same-endpoint returns: no mixed first-order orientations

Continuation of dec14-caterpillar-returnasym.md. The endpoint types agree and the grouped direction step path is palindromic, that is \(x=0\). In the notation in that note, both \(A,B\ge1\). This part excludes all pairs with \(A+B\ge3\), using only four colors. The complementary case \(A=B=1\) is covered by dec14-caterpillar-returnmix.md with the help of the triple sum.

## 1. The paired information

At each position either both readings turn with the same sign, or neither turns. Use returnasym (2),(3): \(S-S'=O(z^3)\) already from \(A,B\ge1\). At a turn, \(\sum X\) is the same on the two words, and at the next order
\[
                \tfrac12 d_{ij}^2\Delta\sum X^2+
                    c_{ij}\Delta\sum Y=0 .
\]
All these sums are over the two readings. Interchanging i,j gives the unordered pair of X values and the sum of Y values. At a nonturn, equality of \(\sum\rho\) forces the unordered pair of marker types including absence: the pair sums with repetition of \(0,-18,12,-28\) are all distinct. The next coefficient gives \(\Delta\sum\rho X=0\).

Write
\[
 y_u=s_u(X_u^+-X_u^-)+\rho_u^+-\rho_u^-.
\]
Use zero conventions for inactive terms. Thus \(y_{T-u}=-y_u\), and the rival values agree up to individual signs. For \(A+B\ge3\) orient the rival so \(B=2,\ A\le2\); if either is infinite the reconstruction is already complete. All ordered turn X and ordered return types agree. Between two consecutive direct turns the total of the true lengths of the ordinary long runs is now fixed, by subtracting all intervening returns from the X difference. The same applies before the first direct and after the last direct, or for the entire path if it has no direct. Therefore \(V_{ij}(u)=d_{ij}^2\zeta_u\), where
\[
                         \zeta_u=\rho_u\Delta X_u
\]
on returns, zero elsewhere. Bound (2) gives \(\zeta_{T-u}=\zeta_u\) and both readings must have a return at each nonzero \(\zeta\).

We claim that then **both types agree with each other at u and the two X values swap**. In fact \(S-S'=O(z^4)\). The order-three equation at these nonturns is
\[
 \tfrac12 d_{ij}^3 \Delta\sum\rho X^2+
         d_{ij}c_{ij}\Delta\sum(\rho Y+\kappa X)=0.
\]
This follows by multiplying returnasym (3); all direction-only diagonal corrections cancel because the direct turns are fixed, as do the type-dependent local order-three terms. Interchanging labels makes the two summands vanish separately. At each return \(\Delta Y=K_h\Delta X\) with \(K_0=-1,K_1=94/3\), since all earlier marker **types** agree, all preceding turn-to-turn lengths are fixed in aggregate, and on the current portion only the ordinary long lengths in phase h vary. The second sum hence gives
\((K_h+\kappa^+/\rho^+)\zeta_u-(K_h+\kappa^-/\rho^-)\zeta_u=0\).
The phase is the same in both readings, and the ratios for the two vertical return types are distinct. Thus the types coincide, so the first sum and the fixed sum of X give the swap. In particular \(\zeta_u y_u=0\).

## 2. The triple constraint

If \(A=B=2\), then \(y=y'=0\) identically. In this case \(U_{ij}=d_{ij}^2\xi\), defined like \(\zeta\) but using the opposite rival reading. The two symmetric arrays \(\xi,\zeta\) are disjointly supported by the just-proved swap rule. The triple equation of returnasym (2) has coefficients \(d_{ij}d_{kj}\) on the unordered products \(\xi_u\zeta_w+\zeta_u\xi_w\). As the labels are permuted, these are proportional to the three cyclic shifts of \((2,-1,2)\), spanning the whole space. Thus all three products vanish. Taking nonzero \(\xi_u,\zeta_w\) both at indices at most \(T/2\), distinct by disjointness, contradicts this.

Now \(A=1,B=2\), so \(U_{ij}=d_{ij}y\). The triple equation is equivalent to
\[
 y_u(\zeta_w-\zeta_v)=y_v(\zeta_u-\zeta_w)=y_w(\zeta_v-\zeta_u),
                  \qquad u+v+w=T .
\]
Indeed the coefficients of these three expressions are the cyclic differences of the three \(\alpha\)'s and their permutations. By disjointness the common value must vanish. Thus every index u with \(y_u\ne0\) is a period of the array \(\zeta\) modulo T, with \(\zeta_0=0\): use the reflected position \(T-u\) as well for wrapped indices, and \(\zeta_u=0\).

Let a and b be the first positive indices of nonzero y and nonzero \(\zeta\), respectively. With \(g=\gcd(T,\{u:y_u\ne0\})\), one has \(b\le g/2<g\le a\), by periodicity and symmetry. Also \(a<T/2\). Put \(e=a+b<T\). Then \(\zeta_e=\zeta_b\ne0\) and the only nonzero y before e is \(y_a\).

## 3. Relative order four

The two-label comparison at mass e for mode i gives, after division by \(E_iE_j G_j h_{ij}z\),
\[
       [z^4]\Delta(F^+_{ij}(e)+F^-_{ij}(e))
                        =d_{ij}^2 c_{ij}\zeta_e y_a.            \tag{1}
\]
Here is a computation retaining all interference terms. Every term with at least three switches has relative difference of order at least five by the polarized bound of returnasym §1. Write \(d=d_{ij}\), and set
\[
 N_v=\sum_{l-k=v}(y_k\zeta_l-\zeta_k y_l).
\]
For switches \(i,j\) then \(j,i\) at k,l, the difference of the product of the two F's averaged over readings has order-three coefficient \(d^3(y_k\zeta_l-\zeta_k y_l)/2\). This is the polarization of the two D factors in returnasym, since the antisymmetric parts have sum \(d y z+\cdots\) and difference \(d^2\zeta z^2+\cdots\) at \(i,j\), and the first changes sign at \(j,i\). The switched order \(j,i,j\) gives the negative. Their full relative contribution is therefore \(d^2(C_j N_e-C_i N_{T-e})/2\), using the leading endpoint ratios. Reflection and periodicity give
\[
 N_{T-u}=2\sum_{k+l=u}y_k\zeta_l=2\zeta_u\sum_{k<u}y_k ,
 \qquad N_u=N_{T-u}
\]
since \(y_u\zeta_u=0\). This proves (1).

At e we have just one common marker type, and the X values swap. Thus the left side of (1) is
\[
                 d^2 c_{ij}\rho_e\Delta\sum XY .
\]
Indeed the terms in X alone of degrees zero through three cancel, as does the term linear in Y. The order-three log term of \(L_{ij}\) has variation linear in the change of the ordinary length in the current phase, hence cancels on summing by the X swap. The indicated term is the remaining cross term in the exponential. Taking \(c_{ij}\ne0\) shows
\[
            (Y_e^+-K_h X_e^+)-(Y_e^--K_h X_e^-)=y_a,           \tag{2}
\]
because \(Y-K_hX\) is unchanged between the two candidates on each reading and \(\rho_e\Delta X_e^+=\zeta_e\ne0\).

But between joins \(Y-K_h X\) is constant. At a turn its change, up to a direction-only correction, is \(-97s_uX_u/3\); at a return it is \(2b_c^*-2/3-2K_h a_c\). The readings have identical direction paths, and the only nonzero y before e is \(y_a\). The half-marker at e is the same. Hence the left side of (2), divided by \(y_a\), is as follows:
\[
\begin{array}{c|ccccc}
\text{asymmetry at a}&\text{turn}&11/\varnothing&00/\varnothing&
                            22/\varnothing&00/22\\\hline
\text{ratio}&-97/3&-191/9&-49&-143/7&-29 .
\end{array}
\]
None equals 1. This proves the assertion.

**Independent arithmetic check.** returnequal.py uses the direct transfer series replay from returns.py, with a length-12 direction and \(\zeta\) supported on odd positions, y at 4 and 8. It compares the actual order-seven two-mode discrepancy at e=5 to (1) moved to one side for both possible vertical marker types on the odd positions, all six ordered marker-type changes at 4 and 8, and all six ordered negative label pairs (72 checks).
