# A fixed-support reduction and the last power-of-two residue class

The fixed claim concerns all positive bases and all three exponents greater than 2, with gcd greater than 1 as conclusion. A primitive solution means that this gcd equals 1. The equation then forces the bases to be pairwise coprime, since any prime dividing two divides the third. [Original problem](https://lefttosolve.com/p/BealConjecture.beal_conjecture)

## Exact inverse for an arbitrary finite support

Fix outer exponents x,z>2 and a finite set S of rational primes. Allow the middle base B to have any support contained in S and the exponent y to vary above 2. Put L=lcm(x,z), a=L/x and c=L/z. There are precisely L^|S| possible coefficients D=∏ p^r(p), 0≤r(p)<L. Consider positive points in ℤ[S⁻¹] on

    v^z = u^x + D.

For every p∈S define k(p) as the least nonnegative integer with
v_p(u)+a k(p)≥0 and v_p(v)+c k(p)≥0. Put t=∏ p^k(p), E=D t^L, A=t^a u and C=t^c v. Retain the point exactly when gcd(A,C)=1 and either E=1 or gcd{v_p(E) : p divides E} has a divisor y>2. Equivalently, that gcd must exceed 2 when E>1. Take any such divisor as the middle exponent, and take B=E^(1/y). For E=1 take B=1 and any y>2.

These operations recover all primitive solutions with the stated support and fixed x,z. Indeed write each valuation of B^y as Lk+r in a primitive solution. Scaling by the resulting t yields the displayed equation. At each p dividing t both original outer bases are units, hence the denominators of u and v have *exactly* exponents ak and ck. At the other primes in S no denominator needs clearing. Thus the least choices recover the original t; a larger choice would introduce a common factor. Conversely the construction gives positive integer outer bases and C^z=A^x+E. The retained gcd and valuation tests are sufficient, including when a prime of S is absent. The signs and gcd tests are essential. With S empty there is just D=t=1.

For each D, apply Bérczes–Evertse–Győry, Theorem 2.1, to f(U)=U^x+D, b=1, exponent z, ground field ℚ and places S together with infinity. The polynomial has degree x≥3 and no repeated root since D>0. Their explicit bounds for the logarithmic heights of u and v give an effective finite set of rational points to inspect: in lowest terms both numerator and denominator are bounded once the height is bounded. Thus each fixed (S,x,z) yields an effectively finite search for primitive **base triples** and their possible E, uniformly in B and y. This statement does not bound the number of exponent labels on a unit base. Taking the union over the unbounded S,x,z gives an exact reduction of the conjecture, without a uniform decision from any finite list of supports. The height bound was not exhausted in this work. [Bérczes, Evertse and Győry, Theorem 2.1](https://arxiv.org/pdf/1301.7168)

## Complete residue projections for x=5, z=3, B=2

Write α³=2 and e=α−1. Take h₀ in {1,2,4,5,7,8,10,11,13,14}, k=floor(h₀/3), r=h₀ mod 3. The preceding norm descent gives five possible twists, C−2^k α^r=e^i g^5, i=0,…,4. Here g is integral since its fifth power is integral and e is an ordinary unit. For h=h₀+15j the same residue tests apply with scalar C/2^(5j) and root g/2^j at the two odd moduli. The representatives 1 and 2 only label classes; the original exponent must still exceed 2. [Derivation of the five twists](twist-descent.md)

The table gives **every** surviving pair of scalar residues for each common twist. Each listed scalar is for the normalized representative. The two scalar residues may differ, as the Chinese remainder theorem permits. A dash means the twist intersection is empty.

| h₀ | i | scalar mod 25 | scalar mod 31 |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | — | — | — |
| 4 | — | — | — |
| 5 | 0 | 0 | 0 |
| 5 | 1 | 4 | 4 |
| 7 | — | — | — |
| 8 | — | — | — |
| 10 | 0 | 0 | 0 |
| 10 | 4 | 15 | 20 |
| 11 | — | — | — |
| 13 | — | — | — |
| 14 | — | — | — |

At 31, α specializes to 4,7,20. At 25, reduction of g modulo 5 suffices by the binomial theorem. The complete scalar projections, including the individual obstructions in empty rows, are in residue-classes.json. An uncached replay exhausts the entire coefficient ring separately at *both* moduli and matches every projection. It avoids both the split-field test and the reduction of the modulus-25 search to lifts from 5. Commands and bounds are in research.md.

Two published theorems remove further cases with no congruence search. For 5|h the equation becomes A^5+(2^(h/5))^5=C³, excluded for nonzero primitive positive bases by Poonen's (5,5,3) result. For 3|h use C³+(−2^(h/3))³=A^5 and Bruin's (3,3,5) result for primitive signed integers. In each case the power-of-two base exceeds 1, so a trivial solution cannot intervene. Together these results and the table leave only h≡1 modulo 15 for positive odd A,C and h>2. [Poonen, *Some diophantine equations of the form xⁿ+yⁿ=zᵐ*](https://bibliotekanauki.pl/articles/1390678.pdf) · [Bruin, *On Powers as Sums of Two Cubes*](https://www.researchgate.net/publication/225615786_On_Powers_as_Sums_of_Two_Cubes)

## Why more primes cannot exclude the last twist by local infeasibility

The signed identity (−1)^x+2=1 works for every odd x>2. Fix any such x, any z>2, and j≥1. Set h=1+xzj, let θ^z=2, and take the single global twist δ=1−θ. The polynomial is Eisenstein at 2. The element δ is a unit of norm −1, an x-th power in ℚ for odd x. The relevant equation is

    C − 2^(xj) θ = δ g^x.

At **every odd prime** take C=2^(xj), g=2^j. The resulting A=−2^(zj) is a unit at that prime, as is C, and the displayed equation is an exact identity there. At **2** take C=1. The local field ℚ₂(θ) is totally ramified of degree z with residue field 𝔽₂. Both 1−2^(xj)θ and δ are units. Their ratio has an integral x-th root by Hensel's lemma at 1: the residue is 1 and x is odd. Taking norms gives an odd 2-adic A (use −Norm(g)). At **infinity** take any real C>2^(xj)·2^(1/z). There is a real x-th root on each real component since x is odd, and a complex root on each complex component. The rational norm equation at this place has A>0. Thus one global twist survives all places, with primitive local coordinates and positivity at the real place. For x=5,z=3 its class is exactly e, since δ=−e and −1 is a fifth power.

This disproves the proposed necessary local obstruction that each twist of each admissible parameter choice must fail somewhere. Local choices of C may vary by place. The odd-place rational seed violates positivity of A and primitivity at 2, and gives no global witness. Demanding a single rational point meeting all conditions is precisely the remaining arithmetic question.

For the residual quintic branch the exact global test is especially simple: find positive u,v∈ℤ[1/2] with v³=u^5+2 and v₂(u)=−3j, v₂(v)=−5j for some j≥1. Clearing denominators gives A^5+2^(1+15j)=C³ with A,C odd; any common odd prime would have to divide 2. The converse is immediate by division. The signed point (−1,1) violates both positivity and the required denominators. This curve has genus 4: its degree-3 map to the u-line has total ramification at five simple roots and infinity, giving 2g−2=−6+6·2=6. No list of its dyadic integral points is claimed here.

All reductions, the local construction and the use of the two published exclusions are written reasoning. The new table is exact integer computation, independently replayed. The complete table and the new global statements have not been checked by Lean.
