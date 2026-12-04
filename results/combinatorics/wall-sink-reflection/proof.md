# A proof of wall–sink reflection

Fix integers \(1\le a<b\) and \(c=a+b\). The wall game excludes moves to negative heaps. The sink game ends in nimber zero whenever its heap is nonpositive. Write \(w\) for wall nimbers, \(s\) for sink nimbers and identify the periodic part of the positive sink sequence with \(\mathbb Z/p\mathbb Z\).

By Theorem 3 and Equation (1) of [Bhagat–Larsson–Manabe–Yamashita, *Additive Sink Subtraction*](https://arxiv.org/html/2601.18715v3#S1), positive sink nimbers have a pure period \(p>c\) and a wall heap \(x\ge0\) is losing exactly when the sink heap \(x+c+1\) is losing. To see \(p>c\) directly, the first \(c\) positive sink heaps are all winning by a terminal move, whereas \(c+1\) is losing by the outcome translation at the losing wall heap \(0\). Denote the wall losing residue class set by \(Z\), and set \(T=\{0,a,b,c\}\).

## Reflection of the losing residues

The last \(c\) residues \([p-c,p-1]\) are disjoint from \(Z\): the outcome translation sends these into the first \(c\) positive sink residues. No two elements of \(Z\) differ by a move because any such residue collision would yield a legal move between two losing wall heaps after taking sufficiently large representatives. Every nonlosing wall heap has a legal move to a losing heap, giving \(Z+T=\mathbb Z/p\mathbb Z\). As \(T=c-T\), also \(Z-T=\mathbb Z/p\mathbb Z\).

Let \(R(z)=-c-1-z\) modulo \(p\). The set \(R(Z)\) is independent under the moves and \(R(Z)+T\) covers all residues, by reflecting \(Z-T\). The reflection preserves the terminal interval \([p-c,p-1]\), so \(R(Z)\) still avoids it. Consequently its cyclic coverage gives a genuinely legal move for each wall heap \(x\ge0\) outside \(R(Z)\): a putative negative destination belongs to \([-c,-1]\), whose residues are excluded. Conversely, move independence keeps every legal option of a heap inside \(R(Z)\) outside that set. These are precisely the recursive conditions defining the wall losing set. Thus
\[
 R(Z)=Z.
\]

## Wall nimbers

Ferguson's pairing principle for the smallest move \(a\) gives the wall 1-class \(Z+a\). The absence of \(Z\) from the last \(c\) residues ensures this translation never wraps across residue 0 in positive representatives for wall heaps. All heaps smaller than \(a\) have wall value 0.

Set \(W_0=Z\), \(W_1=Z+a\), \(W_2=Z-b\), and let \(W_3\) be the remaining residues. The first three sets are disjoint by independence of \(Z\) under \(a,b,c\). Translating \(Z+T=\mathbb Z/p\mathbb Z\) by \(-b\) gives \(W_3\subseteq Z+a-b\). Thus every \(W_i\) is move-independent: the first three are translates of \(Z\), and the last is a subset of a translate.

For heaps in either \(W_2\) or \(W_3\), the actual wall nimber is at least 2 since the 0 and 1 classes are already known. Hence there are legal moves to both known classes by the mex rule. For heaps in \(W_3\) there is also a legal \(a\)-move to \(W_2\), using \(W_3\subseteq Z+a-b\) and the absence of heaps below \(a\) in \(W_3\). Induction on the heap size now gives precisely the displayed wall colors: each color is absent from options with that color and every smaller color can be reached.

## Sink nimbers and reflection

Use the zero-based coordinate \(y=x-1\) for positive sink heaps \(x\). The sink 0-class in these coordinates is \(S_0=Z+c\) by outcome translation, since its representatives lie in \([c,p-1]\) and the first \(c\) sink heaps are nonzero. Put \(S_1=Z\), \(S_2=Z+a\), and let \(S_3\) be the rest. The first three are disjoint, and the original coverage gives \(S_3\subseteq Z+b\). All four sets are move-independent as before.

For a positive heap in \(S_1,S_2,S_3\), the actual sink outcome already gives some move of nimber zero, possibly a terminal move. For \(S_2,S_3\), because \(y\notin Z\), the wall heap \(y\) has a legal option in \(Z\), which is a nonterminal sink option in class \(S_1\) in the \(y\)-coordinate. In class \(S_3\), because \(y\notin Z\cup(Z+a)\), the wall nimber at \(y\) is at least 2 and a legal wall option reaches \(Z+a\), giving a nonterminal sink option in class \(S_2\). Induction on the heap size and move independence now give the actual \(S_i\) colors.

Finally \(y=-b-1-x=R(x)+a\) sends \(W_0,W_1,W_2\) to \(S_2,S_1,S_0\), respectively, by \(R(Z)=Z\); their complements correspond as well. In positive sink heap coordinates this is \(x_{\rm sink}\equiv-b-x\pmod p\), proving Equation (3). □

### Boundary check by direct recurrence

For \(0\le x<b\), only the \(a\)-move can be legal, so \(w(x)=\lfloor x/a\rfloor\bmod2\). For \(b\le x<a+b\), the \(b\)-move has value 0 while the \(a\)-move has value \((\lfloor x/a\rfloor-1)\bmod2\). Thus the mex is 1 when \(\lfloor x/a\rfloor\) is odd and 2 otherwise.
