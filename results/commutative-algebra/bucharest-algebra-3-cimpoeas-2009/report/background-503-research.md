**Earlier working note. The current report supersedes this material.**

# 503 — Cyclic deletion and compression for squarefree Veronese ideals


Conjecture 1.6 asks for $\operatorname{sdepth}(I_{n,d})=d+\lfloor(n-d)/(d+1)\rfloor$ for $n\ge d\ge1$. The archive covered the full range $q=\lfloor(n-d)/(d+1)\rfloor\le5$ and additional cases. Here is a proof for **every $n$ when $d\le8$ and every $d$ when $q\le8$**, plus a reduction for higher parameters.

The squarefree interval problem is to partition all subsets of size at least $d$ with top size at least the claimed depth. The reverse bound follows by counting $(d+1)$-sets in the intervals starting at $d$-sets. Put $q=\lfloor(n-d)/(d+1)\rfloor$. It suffices to treat the tight values $n=(q+1)d+q$, since additional positions can be peeled off: sets not containing the last point require the same bound at $n-1$, and those containing it reduce to $(n-1,d-1)$ with target decreased by one. Induct on $d$ and then $n$, using the whole Boolean lattice for threshold zero. The case $q=0$ is immediate by singletons.

**Deletion.** On the cycle of $n$ labelled positions, let selected points be 1 and others 0. While possible, delete a consecutive string $10^q$ in the remaining cyclic word, keeping the labels of survivors. Two distinct possible deletions cannot overlap since neither starting 1 can lie in the other's zero run. They therefore commute. Induction on word length shows that the final labelled survivors are independent of choices. The word cannot vanish as $n\equiv q\bmod(q+1)$.

For an input $S$ let $F$ consist of the selected points deleted, $|F|=d-j$ for $0\le j\le d$. The survivor set is determined by $F$ alone. Indeed changing all surviving ones to zero leaves the same deletion sequence legal, ending with all zeros. Conversely starting with $F$ alone, every 1 is eventually deleted since the final weight $q\#1-\#0$ is strictly negative and unchanged by deletion, whereas a nonempty irreducible word with a 1 has at most $q-1$ zeros per 1. Denote the resulting survivor positions by $Y_F$, of size
\[
 r=n-(q+1)|F|=(j+1)(q+1)-1 .
\]
Changing any of those zeros to ones preserves the whole chosen deletion sequence, since it avoids the survivors. Thus the original $S$ with this $F$ are exactly $F\cup B$, $B\subseteq Y_F$, with $|S|\ge d$ and irreducible terminal word.

For $j=0$ the survivor set has size $q$, so the whole interval $[F,F\cup Y_F]$ works. For $j>0$, $B$ is nonempty and irreducibility means meeting every cyclic window of $q$ points in $Y_F$. This already ensures $|B|\ge\lceil r/q\rceil\ge j+2$. It remains to partition these hitting families with top sizes at least $q+j$.

**Small deficits.** Set $m=j+1$. Then $r=mq+m-1$, coprime to $m$, and the positive multiples of $m$ less than $r$ are exactly $m,\ldots,qm$. Apply the mark-set construction of 500, §1. Its proof uses precisely those facts and $m\nmid r$. For each interval, the mark set is itself a hitting set, hence has at least $m+1$ points. Every gap $g$ between marks is nondivisible by $m$. Therefore the upper endpoint has size
\[
 \sum_g\lceil g/m\rceil
 \ \ge\ \left\lceil\frac{r+m+1}{m}\right\rceil=q+2.
\]
This handles $j=1,2$ and hence all $d\le2$. Each interval is lifted by adjoining $F$ at both ends. The deletion procedure gives disjointness and coverage.

**Compression.** For $j\ge3$ the marks alone may give too small a top. The next steps combine mark intervals. Keep the transformed cyclic order (multiply the original $Y_F$ indices by $m$ modulo $r$). Every gap between successive marks is uniquely $mh_i+a_i$ with $1\le a_i\le m-1$. Record only the starts $P$ of gaps with $h_i>0$ and those positive $h_i$. Group all mark sets with exactly these data. After each recorded start delete the next $mh_i$ positions, leaving the start itself. In these deleted blocks the positions at multiples of $m$ from the start are independently optional, and all others must be absent. Put $b=\sum h_i$, $p=q-b$. The shortened circle has
\[
 N=m(p+1)-1
\]
positions. All surviving selected points are precisely the marks. Their gaps are now $a_i$, so they hit every $(m-1)$-window. They contain the retained set $P$. The forward distance between any two marks has changed by a multiple of $m$. Thus in the shortened circle every selected point must still have another at positive forward distance divisible by $m$. This forces $p\ge1$. Equivalently, on undoing multiplication by $m$ modulo $N$, they hit every $p$-window.

Conversely these three conditions on the shortened circle suffice. Reinsert the fixed blocks after their recorded starts. Each gap $a_i$ regains exactly the specified multiple of $m$, so the marks and all optional positions are as prescribed. Use 500, §1 for invariance of the hit condition upon inserting optional points. Hence each group consists of an up-set on the shortened circle times a Boolean cube of dimension $b$. It suffices to obtain shortened top size
\[
 K=p+m-1,\qquad
 s=\left\lceil N/\min(p,m-1)\right\rceil
\]
where $s$ is a lower bound for all shortened set sizes by the two window conditions. If $s\ge K$, take singletons. Otherwise use the archived Bracket Lemma and Corollary 8, which give the required partition of **any** up-set with this minimum if $N\ge (K-s+1)(K-1)+1$.

* For $p\le m-2$ one has $s\ge m+2$. The numerical condition follows from $3m-p^2+4p-6\ge0$. This holds throughout $m\le7$ or $p\le6$ in this range, using $m\ge p+2$.
* For $p\ge m$ one has $s\ge p+3$. It suffices that $3p-m^2+6m-8\ge0$, true when $m\le7$ or $p\le6$ in this range.
* For $p=m-1$ the condition reduces to $-m^2+7m-8\ge0$, true for $m\le5$. There remain $m=6,7$ for our claimed parameter ranges.

**Two exceptional shortened sizes.** Here $N=m^2-1$, $s=m+1$, $K=2m-2$. Equality in the $(m-1)$-window count requires equally spaced points, hence any possible minimum set is one of the $m-1$ residue classes modulo $m-1$. Each full class itself satisfies both window conditions: multiplication by $m$ preserves these classes modulo $N$ since $m\equiv1\bmod(m-1)$. In each residue class check positions in increasing order for the first absent one, checking classes successively. Stop as soon as a whole class is present. In that case the remaining choices form a full interval after also requiring $P$, or the branch is empty. The top loses at most $m-1$ absent points, so is large enough.

Otherwise exactly $m-1$ positions are forced absent, and some $f\ge1$ positions have been forced present by the checks. Indeed if $f=0$ the first $m-1$ consecutive positions would all be absent. The untested coordinates form an up-set with lower bound $\max(0,m+2-f)$ since every minimum class has been excluded. If $f\ge K$ there is nothing to prove. Otherwise apply Corollary 8 on $N-(m-1)-f$ positions with target $K-f$, requiring at most $m-4$ levels of extension. The sufficient inequality is
\[
 m^2-m-f\ \ge\ (m-3)(2m-3-f)+1.
\]
For $m=6$ the difference is $2+2f$ and for $m=7$ it is $-3+3f$, both nonnegative. Put the forced positions back. All branches were disjoint. This completes the two cases.

Adjoining the optional deleted positions to the interval tops and lifting by $F$ now proves every tight pair with $d\le6$ or $q\le6$, since $m\le d+1$ and $p\le q$.

### Further extension to eight

The compressed two-window family is symmetric under interchange of $m-1$ and $p$. In fact $m(p+1)\equiv1\bmod N$. Write $a=\min(m-1,p)$ and $c=\max(m-1,p)$. One can label the positions so that the set hits each $a$-window and, after multiplying labels by $c+1$, hits each $c$-window. Any requirement of containing the fixed starts $P$ remains an additional up-set condition. Now
\[
 N=(a+1)(c+1)-1,\qquad K=a+c,\qquad s=\lceil N/a\rceil.
\]
If $c>a$, then $s\ge c+3$, so the archived bound suffices whenever $3c+4a-a^2-3\ge0$. For $a\le8$ this leaves only $(8,9),(8,10),(8,11)$ off the diagonal. On the diagonal $a=c$ only $5\le a\le8$ need a check by the inequality above.

**Decision certificate.** At each node force positions $F$ present and $A$ absent. All remaining conditions define an up-set of the other $N-|F|-|A|$ positions. Enumerate all two-window supports of size $s$ (also $s+1$ on the diagonal), ignoring the extra $P$ constraint. Filter them to the node. Their smallest compatible size, or the first size beyond the enumeration when none remain, gives a lower bound $L$ on total size. Thus a node is proved if $L\ge K$, $|F|\ge K$, or
\[
 N-|F|-|A|\ \ge\ (K-L+1)(K-|F|-1)+1
\]
by Corollary 8 on the untested coordinates with target $K-|F|$ and lower bound $\max(0,L-|F|)$. Otherwise split on a coordinate, or for a short unmet window branch on its first present point. An entirely absent window makes the node empty. These splits give disjoint cylinders, so collecting the partitions proves the required partition. The computation can overestimate the set of feasible small supports because it ignores $P$, which only weakens its size bound.

To verify enumeration, rotate a selected point to zero and list the consecutive gaps $g_i$ on the $a$-window cycle. They are positive, at most $a$, and sum to $N$. The nonnegative deficits $a-g_i$ sum to $da-N$ for a support of size $d$. Stars and bars enumerates all such compositions, and the script tests both windows and restores all rotations. Its variable names are local, with $b$ denoting $c$.

```python
from itertools import combinations
from collections import Counter
def solve(a,b):
 n=(a+1)*(b+1)-1
 k=a+b
 s=(n+a-1)//a
 assert a<=b
 def good(x):
  y=sorted(t*(b+1)%n for t in x)
  return all(v-u<=b for u,v in zip(y,y[1:]+[n]))
 def supports(d):
  deficit=d*a-n
  for div in combinations(range(1,deficit+d),d-1):
   x=[0]+[(a+1)*(i+1)-v for i,v in enumerate(div)]
   if all(0<u-v<=a for v,u in zip(x,x[1:]+[n])) and good(x):
    for j in range(n):yield frozenset((i+j)%n for i in x)
 c=set(supports(s))
 if a==b:c.update(supports(s+1))
 windows=[{(i+j*t)%n for j in range(a)} for i in range(n) for t in (1,a+1)] if a==b else []
 def split(C,F,A):
  f,h=len(F),len(A)
  low=min(map(len,C)) if C else s+1+(a==b)
  if low>=k or f>=k or n-f-h>=(k-low+1)*(k-f-1)+1:return 1
  for W in windows:
   if not W&F and len(W-A)<=1:
    return split([x for x in C if W-A<=x],F|(W-A),A) if W-A else 1
  if not C:
   z=min((sorted(W-A) for W in windows if not W&F),key=len)
   if len(z)>4:raise ValueError((a,b,F,A))
   return sum(split([],F|{v},A|set(z[:i])) for i,v in enumerate(z))
  if a==b==8 and len(A)<8:
   vv=[v for v in range(n) if v not in F and all(z%8!=v%8 for z in A)]
   if vv:
    v=min(vv)
    return split([x for x in C if v in x],F|{v},A)+split([x for x in C if v not in x],F,A|{v})
  freq=Counter(t for x in C if len(x)==low for t in x-F)
  v=min(freq,key=lambda t:(-freq[t],t))
  return split([x for x in C if v in x],F|{v},A)+split([x for x in C if v not in x],F,A|{v})
 print(a,b,n,s,len(c),split(c,set(),set()))
for pair in [(5,5),(6,6),(7,7),(8,8),(8,9),(8,10),(8,11)]:
 solve(*pair)
```

Run the code block with `python3 -I`. The output gives parameters, ground size, minimum size, number of enumerated small supports, and number of successful terminal branches.

```text
5 5 35 7 215 7
6 6 48 8 406 17
7 7 63 9 700 75
8 8 80 10 1128 632
8 9 89 12 5874 361
8 10 98 13 12936 117
8 11 107 14 15301 21
```

Thus all tight cases with $d\le8$ or $q\le8$ follow. For nontight pairs with $q\le8$, the peeling induction at $(n-1,d-1)$ can have a larger quotient. Use the capped lower bound $d+\min(8,\lfloor(n-d)/(d+1)\rfloor)$ throughout that induction instead. Even at a tight pair with quotient above eight, peeling preserves the capped bound. For $d\le8$ induct with no cap using the tight cases for all quotients.

**Remaining gap.** At $a=c=9$ the two-window up-set has $N=99$, $K=18$, $s=11$. The general numerical bound requires 137 positions. The certificate above does not cover this case or settle all larger parameters.

Source: [ALGEBRA-3](https://arxiv.org/abs/0907.1232). The prior comparison uses the archived write-up and the ledger.
