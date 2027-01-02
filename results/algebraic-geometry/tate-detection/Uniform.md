# The cost of detecting a primitive class need not be uniform

**Scope.** This is a proposed mathematical proof with an audit of selected numerical steps, not a fully formalized theorem or a claim of priority. It gives a negative answer to the degree bound suggested in our earlier discussion if the bound is to depend on the field, embedded Hilbert polynomial and rational Galois representations. A bound that also uses the particular equations or their arithmetic complexity is a different question.

## 1. Statement

Fix $k=\mathbf F_5(t)$, an auxiliary prime $\ell\ne5$, and write

$$E_i:\quad y^2=x(x-1)(x-t^{5^i}).$$

Take the smooth projective models with origin at infinity. For $n\ge1$ put $q=5^n$, $(e_1,e_2,e_3,e_4)=(0,4n,6n,8n)$, and

$$X_n=\prod_{j=1}^4 E_{e_j},\qquad H=3\sum_{j=1}^4 L_j,$$

where $L_j$ is the pullback of the origin on factor $j$. This is the Segre embedding of four plane cubics in $\mathbf P^{80}$. Every $X_n$ has Hilbert polynomial $(3m)^4$ and degree $4!\,3^4=1944$. Relative Frobenius isogenies identify their rational étale cohomology as Galois modules. Even the polarization can be matched on rational degree-one cohomology by rescaling the pullbacks by $5^{-e_j/2}$.

For $t_0\in H^4(X_{\bar k},\mathbf Q_\ell(2))$ let the cost be the least $H^2\cdot Z$ of an integral geometric surface with $\int_Z t_0\ne0$. Allowing an extension of the base field only makes finding a detector easier. This measures the degree of the support, with no bound on coefficients. The cost of detecting a space is the smallest ceiling on the individual degrees of a collection separating all its vectors.

**Claims.**

1. There is an explicit algebraic primitive invariant $A$ on $X_n$ of cost exactly $72q^3$.
2. The cost of the whole primitive fixed space lies between $36q^5$ and $72q^5$. Its dimension is always ten. Thus even a sharp count of fixed classes gives no degree ceiling uniform in this sequence.
3. For each fixed $m$, eventually even arbitrary singular divisors in $|mH|$ miss the entire fourfold tensor component. This is a separate argument, since a high-degree surface could lie on a low-degree divisor.

These are results about a sequence of varieties. No individual $X_n$ is a counterexample to rational Tate.

| $n$ | Fourfold degree | Exact minimum for $A$ | Lower bound for joint detection | Constructive upper bound |
|---:|---:|---:|---:|---:|
| 1 | 1,944 | 9,000 | 112,500 | 225,000 |
| 2 | 1,944 | 1,125,000 | 351,562,500 | 703,125,000 |
| 3 | 1,944 | 140,625,000 | 1,098,632,812,500 | 2,197,265,625,000 |

## 2. Two mixed classes

In what follows, subscripts on pairs refer to positions in $X_n$. For $i<j$ let $f_{ij}:E_{e_i}\to E_{e_j}$ be the relative Frobenius of exponent $d=e_j-e_i$. On the pair of curves write

$$\gamma_{ij}=[\Gamma_{f_{ij}}]-[E_{e_i}\times 0]-5^d[0\times E_{e_j}],\qquad D_{ij}=5^{-d/2}\gamma_{ij}.$$

This removes the degree-zero and degree-two Künneth components on the individual factors, leaving the mixed $H^1\otimes H^1$ component. Use the same symbols for their pullbacks. Set

$$A=D_{12}D_{34},\qquad B=D_{13}D_{24},\qquad W=\left(\bigotimes_{i=1}^{4} H^1(E_{e_i,\bar k},\mathbf Q_\ell)\right)(2),$$

where the twist $(2)$ applies once to the whole tensor product. Cup product by $H$ kills $W$ since the cohomological degree on a single curve would become three.

Here are the facts about $W$ needed below.

* [Katz, §15](https://web.math.princeton.edu/~nmk/mellin186.pdf#page=52) gives geometric monodromy $\mathrm{SL}_2$ for the Legendre family in odd characteristic. This connected Zariski closure is unchanged by finite extensions, including purely inseparable extensions which do not affect étale cohomology.
* Via the normalized pullbacks in §1 all four degree-one spaces have the same symplectic basis. The normalized mixed graph $D_{ij}$ becomes the alternating tensor on the two slots, up to a common sign. Indeed pulling the graph back on both factors from the twists to $E_0^2$ gives $5^{e_j}$ times the diagonal, and on the two degree-one slots the normalization multiplies by $5^{-(e_i+e_j)/2}$.
* For the standard two-dimensional representation $V$, the invariants of $V^{\otimes4}$ have dimension two by $V^{\otimes2}=\operatorname{Sym}^2 V\oplus\wedge^2 V$ and self-duality. In a symplectic basis $x,y$, $A$ has coefficient $1$ at $xyxy$ and $0$ at $xxyy$. For $B$ these coefficients are $0,-1$, with the sign from interleaving slots 2 and 3. Their intersection Gram matrix is
  $$\begin{pmatrix}4&-2\\-2&4\end{pmatrix}.$$

Consequently the $W$-component of the class of **every** geometric integral surface $Z$ is $aA+bB$. Indeed it is defined over some finite extension. Pairing with $A,B$ gives

$$r=A\cdot Z=4a-2b,\qquad s=B\cdot Z=4b-2a.$$

In particular $a,b$ are rational numbers independent of the auxiliary prime since $r,s$ are rational intersection numbers and the matrix is invertible. They are integral away from 5. For each $\ell\ne5$ the integral Künneth decomposition is torsion-free here, the normalized isogenies are integral isomorphisms on $\mathbf Z_\ell$-cohomology, and the two displayed tensor coordinates literally read off $a,-b$.

## 3. The divisibility that forces high degree

We claim
$$a\in q^3\mathbf Z,\qquad b\in q^5\mathbf Z.$$

Specialize at $t=2$, at a place above it in a finite extension defining $Z$. The family has good reduction. Specialization of a cycle via the closure over a DVR and the smooth proper base change isomorphism respect cycle classes, cup products and the Künneth factors (see [Fulton, Example 20.3.5 as used in this comparison](https://math.colostate.edu/~achter/math/diagonal.pdf#page=64)). In particular the mixed component of the specialized class is the specialization of $aA+bB$, with the **same coefficients**. The fibre of each curve is now $E:y^2=x(x-1)(x-2)$ over $\mathbf F_5$. Every $f_{ij}$ specializes to $\pi^d$ for the 5-power Frobenius morphism $\pi$.

There are eight points on $E(\mathbf F_5)$ including infinity. The two eigenvalues on $H^1$ are the roots of $z^2+2z+5$, namely $-1\pm2\sqrt{-1}$. In $\mathbf Q(\sqrt{-1})$ choose a place above 5 and label them $\alpha,\beta$ with $\alpha$ a unit and $\beta$ of valuation one there. Their difference is a unit. The following calculation uses rational étale cohomology with algebraic coefficients, not an identification of an étale lattice with a crystalline lattice.

For an endomorphism $g$ of $E$ let $\gamma_g$ denote the mixed part of its graph as above. Form the divisor with Gaussian rational coefficients
$$J=\frac{\gamma_\pi-\alpha\,\gamma_{\mathrm{id}}}{\beta-\alpha}.$$
Its coefficients are integral at the chosen place above 5. Therefore the intersection of the specialized integral cycle with either $J_{12}J_{34}$ or $J_{13}J_{24}$ is integral there.

To evaluate these two numbers, choose eigenvectors $x,y$ with eigenvalues $\alpha,\beta$ and pairing one. Since $\gamma_{\pi^d}=(\pi^d\times 1)^*\gamma_{\mathrm{id}}$, its two terms are, up to a common sign,
$$\alpha^d x\otimes y-\beta^d y\otimes x.$$
Thus $J$ selects just the second term with unit coefficient up to sign. Pairing the four slots with $J_{12}J_{34}$ selects the $xyxy$ coefficient and kills the crossing tensor $B$. The other pairing selects $xxyy$ and kills $A$. All other Künneth summands pair to zero. The two intersection numbers are, up to signs,
$$a\frac{\alpha^{6n}}{5^{3n}},\qquad b\frac{\alpha^{10n}}{5^{5n}}.$$
These identities hold in the Gaussian number field since both sides are algebraic intersection numbers there and the calculation may be done after an embedding into an algebraic closure of $\mathbf Q_\ell$. Taking valuations gives the claim, using integrality away from 5 from §2. No assumption on Tate for the special fibre is needed.

## 4. Effective witnesses and a matching lower bound

Let $m_{ij}=5^{d/2}$. The curve at the halfway exponent $e_i+d/2$ maps to the two factors by Verschiebung back to the first and Frobenius forward to the second. Use either sign on the latter map, and denote the two images by $C_{ij}^\pm$. These are embedded elliptic curves. The common kernel is trivial because the first kernel is étale and the second connected on this ordinary generic curve. Both projections have degree $m_{ij}$.

Their mixed graph components are $\pm\gamma_{ij}$. Indeed the correspondence from the first curve to the second is the second map composed with the dual of the first, which is exactly $\pm f_{ij}$. Equivalently a correspondence from a parametrized curve acts by pullback along the first map followed by pushforward along the second. Thus
$$[C_{ij}^\pm]=m_{ij}(L_i+L_j)\pm\gamma_{ij}.$$
The two classes are nef since they are effective divisors on an abelian surface, pulled back to the product. Put $U_{ij}^\pm=[C_{ij}^\pm]/m_{ij}$. Then $D_{ij}=(U_{ij}^+-U_{ij}^-)/2$ and $L_i+L_j=(U_{ij}^++U_{ij}^-)/2$.

For an effective surface $Z$, nonnegativity of the four intersections with products of nef classes implies
$$|D_{ij}D_{kl}\cdot Z|\le (L_i+L_j)(L_k+L_l)\cdot Z
 \le H^2\cdot Z/18$$
for disjoint pairs, since $H^2=18\sum_{i<j} L_iL_j$. Write $d_Z=H^2\cdot Z$. In particular $18|r|,18|s|\le d_Z$.

* If $b\ne0$, then $6b=r+2s$ implies $d_Z\ge36|b|\ge36q^5$.
* If $b=0$ and $r\ne0$, then $d_Z\ge72|a|\ge72q^3$.

Since $q\ge5$, every detector of $A$ costs at least $72q^3$. Equality is attained by $C_{12}^+\times C_{34}^+$, whose mixed component is $q^3 A$ and whose degree is $18(2q^2)(2q)=72q^3$. This proves the exact minimum.

The primitive class $A+2B$ pairs by $6b$, giving the joint lower bound $36q^5$. For the joint upper bound use both midpoint products for matchings $12|34$ and $13|24$. The latter costs $72q^5$. Complete the list by coordinate surfaces and products of one midpoint curve, one point and one full curve. These additional degrees are $18$ or at most $36q^4$.

Indeed the Künneth types in degree four are permutations of $(2,2,0,0)$, $(2,1,1,0)$ and $(1,1,1,1)$. Their invariant dimensions are respectively $6,12,2$ by the same $\mathrm{SL}_2$ calculation. The indicated surfaces span them by successively subtracting components of the preceding types. The pairing on the invariant space is nondegenerate by semisimplicity of the geometric $\mathrm{SL}_2$ action and equality of its invariants with the arithmetic invariants here. Hence they detect all invariant classes. Degree two has invariant dimension $4+6=10$, so hard Lefschetz gives primitive fixed dimension $20-10=10$.

For comparison, in the four-parameter family of independent Legendre curves the geometric group is $\mathrm{SL}_2^4$ and the fourfold tensor has no invariants. The classes above are among the new arithmetic classes in the specialization problem. They are algebraic from the outset. The obstacle is the cost of representing or detecting them.

## 5. Even the degrees of detecting divisors cannot stay bounded

A divisor is a threefold. Detecting by restriction to a divisor is different from exhibiting a surface pairing nontrivially with the class. The preceding degree calculation alone does not exclude small divisors. We give a second argument.

Let $U=(\mathbf A^1-\{0,1\})^4$ over $\mathbf F_5$ and consider the product family of four independent Legendre curves, with the same polarization. Omit twists in this section. The local system $W$ of tensor products of four first cohomologies has rank 16. Its geometric monodromy is dense in $\mathrm{SL}_2^4$ by varying each parameter separately, using [Katz, §15](https://web.math.princeton.edu/~nmk/mellin186.pdf#page=52). It remains geometrically irreducible on every generically finite dominant cover after restriction to suitable opens. Indeed the separable part has finite-index image and the purely inseparable part does not change étale covers.

Fix $m\ge1$. The locus of tuples admitting any geometric divisor $D\in |mH|$ for which $W\to H^4(D)$ is nonzero is constructible. The relative linear system is a projective bundle by constant cohomology dimensions. Apply [proper base change and constructibility](https://www.jmilne.org/math/CourseNotes/LEC.pdf#page=127) to its universal divisor, stratify so the restriction map is between lisse sheaves, and project the nonzero-rank locus by Chevalley. No smoothness of $D$ is imposed.

If the locus were dense it would contain the generic point. Choose such a divisor over a finite extension of the parameter function field, spread out over the corresponding generically finite cover, and shrink so all the maps are lisse of constant rank. By irreducibility the nonzero restriction would be injective. Take a closed point of this open with the four curves ordinary. Such points exist because the ordinary locus is a nonempty open. Let $Q$ denote the size of its residue field.

On this fibre $W$ is pure of weight four and has a Frobenius eigenvalue that is a 5-adic unit, the product of the four ordinary unit roots. To check a singular target, take a proper surjection from a disjoint union $Y$ of smooth projective alterations of its reduced components, after finite residue extension if needed. The kernel of $H^4(D)\to H^4(Y)$ has weights at most three. Indeed by [proper cohomological descent](https://math.stanford.edu/~conrad/papers/hypercover.pdf) its filtration pieces come from $H^{4-a}$ of proper iterated fibre products for $a\ge1$, so apply the [compact-support weight bound](https://math.stanford.edu/~conrad/Weil2seminar/Notes/L24.pdf#page=1). The pure weight-four image therefore still injects into $H^4(Y)$. But hard Lefschetz identifies fourth cohomology of a smooth projective threefold with its second cohomology twisted by $(-1)$. Frobenius eigenvalues are divisible by the residue-field size as algebraic integers. None is a 5-adic unit. Passing to a finite residue extension raises eigenvalues to powers and preserves the contradiction.

Thus for each fixed $M$, some dense open avoids every such divisor of degree parameter $1\le m\le M$. Our explicit tuple of parameters lies in this open for all sufficiently large $n$. In fact the substitution
$$(t_1,t_2,t_3,t_4)=(t,t^{q^4},t^{q^6},t^{q^8})$$
takes a monomial of multidegree $(a,b,c,d)$ to an exponent $a+bQ_0^2+cQ_0^3+dQ_0^4$ with $Q_0=q^2$. Distinct monomials of any fixed polynomial give distinct exponents as soon as $Q_0$ exceeds its partial degrees. Take a nonzero polynomial vanishing on the excluded proper closed subset. This proves eventual avoidance over the **same** field $\mathbf F_5(t)$.

The result also rules out detectors with bounded projective degree of their images. A closed integral subset of dimension $s\le3$ and degree $\delta$ in projective space lies in a hypersurface of degree at most $\delta$ missing a chosen point of $X$ outside the subset. Project generically to $\mathbf P^{s+1}$ with the fibre of that point disjoint from the subset. The projection on the subset is finite, so its hypersurface image has degree at most $\delta$. Pull the equation back. A class that restricts to zero on the resulting divisor restricts to zero on the subset, hence along any morphism factoring through it. This argument gives divergence of divisor costs, without an explicit rate.

## 6. Which uniformity question remains?

* The theorem rules out a bound in terms of dimensions, field, polarization type here, embedded Hilbert polynomial, and rational cohomological representations, even taken together. In particular analytic counts of constituents cannot give such a bound. See also [Long on counting versus certifying cycles](https://hexagonmath.org/pdf/2612.12993v1#page=4) and [Jiang on costs of geometric detection](https://github.com/LabmemJiang/Arithmetic-Theory-of-Geometric-Support). The number-field Langlands results are not hypotheses in this positive-characteristic example.
* The coefficients of the equations do grow. The largest pole order of the Legendre parameters at infinity is $q^8$. On this particular sequence the exact cost in §4 is $72(q^8)^{3/8}$ and the joint cost is between $36(q^8)^{5/8}$ and $72(q^8)^{5/8}$. This is a measure of the displayed parameter complexity, not a claim about a minimal height over all models.
* For **one fixed** fourfold, if every primitive invariant is detectable by a surface, finite dimensionality already gives a finite bound by selecting a basis of the resulting separating functionals. Just asserting existence of such a bound for each input individually would assume the central missing conclusion. Finding an independent, effective input-dependent bound and proving that it works is still open here.
* For a fixed number-field model there is a useful conditional test. Fix a finite list of Hilbert polynomials for surfaces. Outside finitely many places the corresponding relative Hilbert schemes are flat by [generic flatness](https://stacks.math.columbia.edu/tag/0529). At such a good place a tuple of geometric surface points lifts in the sense of specialization from characteristic zero, by [lifting generalizations](https://stacks.math.columbia.edu/tag/03HV), or by a trait through each point. A full-rank pairing against the specialized **global** fixed vectors then gives the same rank generically by specialization compatibility. One can choose algebraic points on the same components after extension and descend invariant combinations by trace. This supplies a test once witnesses are found. It gives no existence theorem for them.

## 7. Verification boundary

[Uniform.lean](Uniform.lean) checks six numerical statements including the degree inequalities given the geometric inputs, unboundedness and the base-expansion calculation. [check_uniform.py](check_uniform.py) checks the finite point count, tensor signs, Gram matrix and sample degrees, with results in [uniform.log](uniform.log). The geometry, specialization, divisibility proof and monodromy arguments are in prose and should be independently reviewed. Run **sh check.sh** and **python3 check_uniform.py** from this directory.
