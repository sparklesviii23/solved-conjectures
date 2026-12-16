# Diameters of parabolic-taxicab circles for radius at most 30, and the even-chord property

**Pomirleanu Vlad-Andrei** · George Emil Palade University of Medicine, Pharmacy, Science, and Technology of Târgu Mureș · December 2026

PDF: [`paper.pdf`](paper.pdf) · source: [`paper.tex`](paper.tex)

## Abstract

Cobeli, Raghavan and Zaharescu ask for the diameter of the circle $`\partial B(O,r)`$ in the parabolic-taxicab distance on $`\mathbb Z^2`$, and they give the value for $`r=6`$. We compute the exact diameter for every $`r\le30`$ by exhaustive breadth-first search. We also prove that every chord of such a circle has even length, which settles part (ii) of the same problem. No closed formula for the diameter is proved.

## Definitions

Following \[1, Section 1\], a step on $`\mathbb Z^2`$ is one of the four unit moves or one of the maps $`L'(x,y)=(-x+2y+1,y)`$ and $`L''(x,y)=(x,2x-y+1)`$. The distance $`d(P,Q)`$ is the least number of steps from $`P`$ to $`Q`$. Let $`\partial B(O,r)=\{X:d(O,X)=r\}`$ and $`\operatorname{diam}(r)=\max\{d(P,Q):P,Q\in\partial B(O,r)\}`$.

<div class="conjecture">

**Conjecture 1** (\[1, Problem 2.1(i)\]). Find $`\operatorname{diam}(r)`$ for $`r>3`$.

</div>

## Even chords

<div class="proposition">

**Proposition 2**. *For all $`P,Q\in\mathbb Z^2`$, $`d(P,Q)\equiv(x_P+y_P)-(x_Q+y_Q)\pmod2`$. In particular every chord of $`\partial B(O,r)`$ has even length, and $`\operatorname{diam}(r)\le 2r`$.*

</div>

<div class="proof">

*Proof.* Each step changes $`x+y`$ by an odd number: $`L'`$ changes it by $`-2x+2y+1`$, $`L''`$ by $`2x-2y+1`$, and a unit move by $`\pm1`$. So $`d(P,Q)`$ has the parity of the change of $`x+y`$. For $`X\in\partial B(O,r)`$, $`x_X+y_X\equiv r`$; so two points of the circle are at even distance. The bound $`2r`$ is the triangle inequality through $`O`$. ◻

</div>

## Computation

The program `code/diam.c` computes $`\partial B(O,r)`$ by breadth-first search from $`O`$, then runs a breadth-first search to depth $`2r`$ from every point of the circle, in the box $`[-800,800]^2`$. The program flags any step that leaves the box; no step leaves it for $`r\le13`$. The circle sizes $`4,10,22,38,60,86,118,\dots`$ and $`\operatorname{diam}(6)=10`$ agree with \[1\].

<div class="center">

|                            |     |     |     |     |     |     |     |     |     |     |     |     |     |
|:--------------------------:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
|           $`r`$            |  1  |  2  |  3  |  4  |  5  |  6  |  7  |  8  |  9  | 10  | 11  | 12  | 13  |
| $`\operatorname{diam}(r)`$ |  2  |  4  |  6  |  6  |  8  | 10  | 10  | 12  | 14  | 16  | 16  | 18  | 20  |

</div>

The defect $`2r-\operatorname{diam}(r)`$ is $`0,0,0,2,2,2,4,4,4,4,6,6,6`$; it increases at $`r=4,7,11`$. The output `code/diam13.log` gives a diametral pair for each $`r`$.

For larger $`r`$ the coordinates of points at distance $`2r`$ grow quickly, so the fixed box is not sufficient. The program `code/diamh.c` repeats the computation with an unbounded hash table and 64-bit coordinates (with an overflow check that never fires), and reproduces the values above. For $`14\le r\le30`$ it gives

<div class="center">

|                            |     |     |     |     |     |     |     |     |     |
|:--------------------------:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
|           $`r`$            | 14  | 15  | 16  | 17  | 18  | 19  | 20  | 21  | 22  |
| $`\operatorname{diam}(r)`$ | 22  | 22  | 24  | 24  | 26  | 28  | 30  | 30  | 32  |
|           $`r`$            | 23  | 24  | 25  | 26  | 27  | 28  | 29  | 30  |     |
| $`\operatorname{diam}(r)`$ | 34  | 36  | 36  | 38  | 40  | 40  | 42  | 44  |     |

</div>

(`code/diamh.log`). The defect $`2r-\operatorname{diam}(r)`$ increases by $`2`$ exactly at $`r=4,7,11,15,17,21,25,28`$, and equals $`16`$ at $`r=30`$, so it grows roughly like $`4r/7`$; the gaps $`3,4,4,2,4,4,3`$ between consecutive increases do not suggest a simple rule. We do not propose a formula from these data.

## References

\[1\]  
C. Cobeli, A. Raghavan and A. Zaharescu, *On the central ball in a translation invariant involutive field*, arXiv:2408.01864.
