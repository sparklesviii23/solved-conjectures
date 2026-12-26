# A rational quadratic counterexample with five triangular auxiliary coordinates

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/algebraic-geometry/bucharest-wave2-upb-ase-utcb-ifin-6-goursac-2014/report) · Proposed counterexample

## Abstract

The proposed equality of the restricted Jacobian classes fails for $(n,d;n')=(8,2;3)$. A three-variable polynomial map attributed to Alpöge in Gao’s account has three rational points with the same image. Five triangular auxiliary coordinates give a quadratic lift. Exact expansion checks the determinant on the required slice and the substitution back into the original map. The three inverse images persist under the lift.

## Introduction

### The problem

A polynomial map may pass a restricted Jacobian test yet fail the proposed inverse condition. Starting from a three-variable example, five auxiliary coordinates reduce the equations to degree two. Exact identities check the resulting eight-variable example and identify the failed implication.

### Method

The auxiliary equations determine the five added coordinates successively. On their zero section, substitution recovers the three original output coordinates. The determinant test must be evaluated on this section with the auxiliary equations imposed.

## Statement and prior construction

[De Goursac et al., arXiv:1411.6558, Definition 1.5 and Conjecture 1.7, pp. 3–4](https://arxiv.org/pdf/1411.6558#page=3) ask whether \(J^{\rm lin}_{n,d;n'}=J_{n,d;n'}\) for **all** \(n\ge n'\ge0,\ d\ge1\). The answer is **no**, even at \((n,d;n')=(8,2;3)\). The construction starts with Alpöge's three-variable map as given in [Gao, arXiv:2608.00222, §3.4, Theorem 3.3, pp. 8–9](https://arxiv.org/pdf/2608.00222#page=8). Below the calculation verifies all needed identities directly before applying a small quadratic lift. No appeal to a general solution of another conjecture is necessary.

## Three-variable witness

Put
\[
 u=1+xy,\quad B=uz+3y^2,\quad A=uB+y^2,\quad D=xz,\quad
 g=5-3u-xD,\qquad
 f(x,y,z)=(uA,\ y+3xA,\ xg).
\]
Its degree is seven. The three distinct points
\[
 (0,0,-1/4),\qquad (1,-3/2,13/2),\qquad (-1,3/2,13/2)
\]
give \((-1/4,0,0)\), as is seen by substitution. In particular at the latter two points \(u=-1/2,\ B=7/2,\ A=1/2,\ g=0\).

For an exact determinant calculation put \(w=gu,\ C=xg\),
\[
 P=-3w^2+4w+2g,\qquad Q=-w^3+w^2+gw.
\]
Expansion gives \(Cf_2=P,\ C^2 f_1=Q\). For example \(x^2 A=u^2(5-3u-g)+(u-1)^2(3u+1)=1+u-gu^2\), which gives both identities. On the nonempty open set \(C\ne0\), use the transformations
\[
 (x,y,z)\longmapsto(x,g,u)\longmapsto(C,g,w)
       \longmapsto(C,P,Q)\longmapsto(C,P/C,Q/C^2)
       \longmapsto f .
\]
Their respective Jacobian determinants are \(x^3,\ g^2,\ 2g,\ C^{-3},\ -1\). In the third step \(2(-3w^2+2w+g)-w(-6w+4)=2g\). Hence \(\det Jf=-2\) there and identically by polynomiality. Already \((3,7;3)\) refutes the universal assertion.

## A proper slice in degree two

Use independent variables \((x,y,z,U,V,W,D,G)\). The first block and the remaining five coordinates are
\[
 \begin{split}
 F_1&=(UW,\ y+3xW,\ xG),\\
 F_2&=(U-1-xy,\ V-Uz-3y^2,\ W-UV-y^2,\ D-xz,\ G-5+3U+xD).
 \end{split}
\]
Every coordinate has total degree at most two. At every fixed \((x,y,z)\), the last block is a triangular polynomial automorphism in the five auxiliary variables with diagonal one. Its zero is \((u,B,A,xz,g)\). The coordinate change keeping the first three variables and replacing the others by \(F_2\) has determinant one. In these coordinates the map is \((H(x,y,z,F_2),F_2)\) with \(H(\cdot,0)=f\), so its determinant along \(F_2=0\) is \(-2\). This checks all conditions of \(J^{\rm lin}_{8,2;3}\).

Lift each of the three colliding points by its unique zero of \(F_2\). They now have the same image \((-1/4,0,\ldots,0)\) on the required target slice. Thus there is no unique inverse there. Even a polynomially selected right inverse would project to a polynomial right inverse \(s\) of \(f\). Then \(Js\) is invertible by the chain rule, so the image of \(s\) contains a Euclidean open set on which \(s\circ f\) is the identity. Polynomiality gives \(s\circ f={\rm id}\) everywhere, contradicting the collisions. This rules out even that weaker reading of \(J_{8,2;3}\).

## Verification and scope

[verify.py](verify.py) uses sparse integer polynomial dictionaries and rational point evaluation in the standard Python library. It independently expands the determinants of both full Jacobian matrices, substitutes the zero section in the second determinant, and checks all three images.

    # In the directory containing the source files
    python3 -I verify.py

The result is in [check.log](check.log). The midpoint proof for ordinary quadratic Keller maps cannot be applied to this lift, since the determinant is only required constant on a nonlinear slice. The single quadratic witness settles Conjecture 1.7. Questions about the smaller free dimension two are separate and do not enter the disproof.

## References and supporting material

A. de Goursac, A. Sportiello, A. Tanasa, *The Jacobian Conjecture, a Reduction of the Degree to the Quadratic Case* (2014), [arXiv:1411.6558](https://arxiv.org/abs/1411.6558).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)

[check.log](check.log) · [verify.py](verify.py)
