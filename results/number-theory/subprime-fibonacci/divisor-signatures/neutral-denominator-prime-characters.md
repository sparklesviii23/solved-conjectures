# two exact denominator-prime characters for neutral cycles

In the positive primitive E/B/C sector without D, any genuine cycle containing E obeys the two finite modular word rules below (the mod-seven rule when C occurs, as necessarily holds in the E-containing height-balanced cycle considered previously). They are all-length necessary cycle constraints. They do not prove any escaping orbit or eventual cycling.

Write N_w for the product of the integer matrix numerators in (H,Z) coordinates and D_w for the product of their denominators. They are B numerator [[10,0],[8,−1]], C [[28,0],[−2,1]], E [[100,36],[0,1]], with denominators 10,28,100. Their determinants are minus, plus and plus their respective denominators. Therefore det N_w=(−1)^(B_tot) D_w. If the rational word fixes a nonzero state, its characteristic equation at D_w gives the exact equality tr N_w=D_w+(−1)^(B_tot). For a dividing prime of D_w the required trace is just this sign, and rank-one letters factor the trace into connecting scalars.

**Modulo five.** The rank-one letters are B=e2(3,4) and E=(1,1)^T e2^T; C=[[3,0],[3,1]] is invertible. For consecutive B/E letters in the cyclic word, let r be the number of intervening C tokens. Put a=3^r mod5, which takes 1,3,4,2 in order. With initial rank-one image e2 from B, the connector scalars to B and E are −1,1 irrespective of r. With initial image (1,1)^T from E, they are 3−a to B and 2−a to E. Factoring out (-1) for every destination B, the normalized cyclic trace is the product of the following rows, with every factor from a B source normalized to one:
    E to B: [3,0,1,4] for r mod4 = 0,1,2,3.
    E to E: [1,4,3,0] in the same order.
Thus the product must be one. In particular E C^r B with r≡1 (mod4) and E C^r E with r≡3 (mod4) cannot appear cyclically, even in otherwise arbitrary surroundings. For the remaining factors, if n3 and n4 count residues three and four, the exact condition is 3n3+2n4≡0 (mod4).

**Modulo seven.** The rank-one C is e2(5,1). The invertible B,E numerators preserve the following four projective states, chosen with representatives z for which (5,1)z=1:
    z0=(0,1), z1=(3,0), z2=(6,6), z3=(5,4).
Start in state 0 after every C. B permutes the states by [0,3,1,2] and contributes scalar −1 on every state. E permutes them by [2,1,3,0] and contributes scalar [6,2,5,4], respectively. Upon returning to C, evaluation of (5,1) on the normalized terminal state is one, so no additional scalar is needed. After taking out the sign of all B, the product of E scalars over the cycle must be one. Equivalently, relative to primitive root three modulo seven, sum E weights [3,2,5,4] along the current states and require zero modulo six. This yields a four-state cyclic word character without enlarging any period cutoff. Unlike the modulo-five condition no single connector vanishes.

The rank-one factorization used in both cases follows by multiplying consecutive u v^T matrices separated by invertible products and taking the trace at the last cyclic return. The replay compares the predicted trace (including its sign) with direct 2-by-2 modular multiplication on every word of lengths one through eight.

[Exact arithmetic replay](verify_neutral_denominator_prime_characters.js).
