# Exact 2-adic cylinders of neutral words

**Pomirleanu Vlad-Andrei · 2 December 2026**

For the four [neutral phase matrices](neutral-phase-matrices.md) A,B,C,D, consider only the 2-adic execution of the prescribed divisions: the input pair is odd–odd, one demands the exact halving count of the chosen phase, and division by odd labels is interpreted in Z_2. This deliberately does not enforce primality or least prime factors. Every finite neutral word admits precisely a single slope residue class modulo 2^(1+sum h), and every infinite neutral word has precisely one odd 2-adic slope executing it. Thus the halving-divisibility part alone cannot exclude even a highly growing infinite symbolic word in either of the two neutral sectors.

For a pair of units x,y use r=y/x. The four forward fractional linear maps have (numerator and denominator respectively)
 A: (6+8r)/(1+3r), B: (2+4r)/(5+15r),
 C: (10+26r)/(3+5r), D: (4+8r)/(21+35r).
Their h values are 1,1,2,2; the exact input halving domains are r≡3 mod4 for A,B and r≡5 mod8 for C,D, by the valuation of y−x. On these domains numerator and denominator each have 2-adic valuation exactly h, verified by reducing modulo 2^(h+1). The actual matrix update therefore maps both coordinates to units. Odd-label divisions are units in Z_2. Their inverse maps at an odd output s are
 A: (6−s)/(3s−8), B: (2−5s)/(15s−4),
 C: (10−3s)/(5s−26), D: (4−21s)/(35s−8).
All have odd denominators. Each is a similarity with norm factor 2^(−h), by subtracting the two fractional linear values (their determinant has valuation h). Its image is the desired whole halving domain: it lies in that residue class by evaluating one output, and modulo 2^(t+h) the similarity injects all 2^(t−1) odd residues modulo 2^t into the class, which has exactly the same number of residues. Completeness gives surjectivity. The same proof applies to a composition of inverse maps, whose scale is 2^(−sum h). Hence its image is the single residue class asserted. The nested cylinders of prefixes in an infinite word intersect in exactly one point.

For an actual primitive positive trajectory this slope would additionally have to be rational with a particular positive integral representative, plus satisfy all specified prime and least-factor tests. Neither follows from the cylinder theorem. Also distinct words can share a cylinder (A and B already do at length one). The next target is an arithmetic constraint linking the two or more recurrent p-adic places on one rational seed, rather than a stronger standalone 2-adic guard.

[Exact replay](verify_neutral_two_adic_cylinders.js).
