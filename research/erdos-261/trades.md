# A finite construction for every start with multiplicity at most three

The distinct-index requirement in Erdős 261(ii) is essential here. This note solves a weaker variant with bounded repetitions. It gives the same prescribed start and has no end error.

Write $w_j=j/2^j$. For every $n\ge1$ there are integers $d_j\in\{0,1,2,3\}$ supported on
$$
 n<j\le n+\lfloor\log_2 n\rfloor+11,\qquad
 \sum_j d_jw_j=w_n.
$$
At least two different indices occur. The positions of all triples are isolated. In fact they come from a single binary word, and all indices in the separate closing segment have multiplicity at most two.

## 1. Independent corrections

First take $n\ge 127$. Choose the largest $t$ satisfying $2^{t+1}\le n+t+2$. Set $H=n+t$, $B=H+2$ and $L=2^t$. Then $2L\le B<4L$ and $t\le\lfloor\log_2 n\rfloor+1$ since $t\le n$ and $L\le n+1$. The baseline word uses every index from $n+1$ through $H$ once. Its scaled shortfall is
$$
 2^H\left(w_n-\sum_{j=n+1}^H w_j\right)=B-2L.
$$
For each $j$ in this interval independently, replace that original copy of $w_j$ by two copies of $w_{j+1}$ or leave it alone. Each replacement adds
$$
 2w_{j+1}-w_j=2^{-j}.
$$
This realizes every correction $g/2^H$ for $0\le g<L$. With the bits $b_j$ of $g$ in descending order, $b_n=0$, the coefficients are $1-b_j+2b_{j-1}$ and $2b_H$ at $H+1$. A triple occurs exactly at a transition $1\to0$. In particular two triples cannot occur at adjacent positions.

If $B<3L$, use $g=B-2L$ and stop. Otherwise $B/4<L\le B/3$. It suffices to add an integer $A$ in scaled units, using positions $H+2$ through $H+10$ with multiplicities at most two, such that $2L\le B-A<3L$.

## 2. A small certificate for the closing segment

For each $H\ge127$, there are two attainable integers $A_1,A_2$ with
$$
 3A_1\le B,\qquad 4A_2\ge B,\qquad 3A_2-2A_1\le B. \tag{1}
$$
The certificate below has one row per class of $H$ modulo the indicated modulus. A word $v$ gives the digits at $H+2,H+3,\ldots$, padded on the right with zeros through $H+10$. Its scaled value is
$$
 A_v=\sum_{i=2}^{10}d_i(H+i)2^{-i}.
$$
A dash repeats the first word.

```text
 H mod  modulus   first      second
   1       4      02         -
   2       4      1          -
   0      16      021        -
   3      16      0202       11
   4      16      002        101
   7      16      0102       1002
  11      16      0002       11
   8      32      00122      102
  28      32      001        01122
  31      64      010022     0221
  47      64      0021       020022
  56      64      01111      102
  63      64      012122     0221
  12     128      001        1002102
  15     128      0021       020011
  24     128      0010002    102
  44     128      001        1001202
  76     128      0022102    11022
  88     128      1010002    102
  79     256      0021       02110202
 108     256      001        0200021
 207     256      000011     02002002
 236     512      001        100200022
 492     512      001        100020022
```

For verification, these classes partition the 512 residues modulo 512. For each column write $1024 A_v=xH+y$. Check $xh+y\equiv xm\equiv0\pmod {1024}$ for a row $h\bmod m$. These two tests give integrality. Each of the three differences in (1), with larger side minus smaller, is linear in $H$. Its value at 127 and its slope are both nonnegative. [The certificate checker](check_trades.py) performs just these integer tests and checks the initial range directly.

Now if $B-A_1<3L$ take $A=A_1$, since $B-A_1\ge2B/3\ge2L$. Otherwise
$$
 2L\le\tfrac23(B-A_1)\le B-A_2\le3B/4<3L.
$$
Take $A=A_2$ in this case. In either case put $g=B-A-2L$. This proves the claimed exact identity, with more than one index because $t\ge4$ and the coefficient at any $1\to0$ transition is positive, while a string of consecutive ones after the first one contributes twos. More directly, a singleton of multiplicity at most three would require $n(2^i-d)=di$ for $i\ge1$, $d\in\{1,2,3\}$ with $2^i>d$. This forces $n\le6$.

For $1\le n<127$ the same finite certificate and correction formula can be checked directly, with $1,2,6$ handled separately. For $1,2$ take $w_3+w_6+w_8$. For $6$ take $2w_8+w_9+2w_{11}+w_{12}$. Run `python3 check_trades.py` to reproduce the certificate, the finite initial check and additional examples through 100,000 and near large powers.

## 3. What blocks the distinct version

With the baseline fixed and no higher corrections, requiring multiplicity at most two forbids every $1\to0$ transition. Only $t+1$ correction words remain. Requiring distinct indices forces every bit to be zero, since a one produces a coefficient of at least two at the next position. Separately, [the long-span obstruction](multicarries.md) proves that no bounded additive enlargement of this logarithmic span works with distinct indices for every starting integer. Any conversion to the desired form must fundamentally change the range of positions.
