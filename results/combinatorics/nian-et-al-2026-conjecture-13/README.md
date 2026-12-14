# 130 · Nian et al., Conjecture 13 - A 14-vertex counterexample for q-deformed graphical arrangements

**Status: Disproved**

Take a seven-cycle with vertices $v_i$ indexed modulo seven. Add seven independent vertices $w_i$. Join $w_i$ to $v_i$, $v_{i+1}$ and $v_{i+3}$.

At $z=q^3$, the count for the arrangement has an extra term exactly in characteristic two. The seven triples of neighbors form the lines of the Fano plane. A labeled projective frame contributes to the count only when its three diagonal points are collinear.

Thus one polynomial in $q$ and $z$ cannot give the characteristic polynomial for all prime powers. This disproves the polynomiality requirement in Conjecture 13.

- [Conjecture and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact counts](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks compare a recursive count with direct assignment in the projective planes over the fields of orders two and three.
