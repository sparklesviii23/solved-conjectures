# Adjacent drops in permutations avoiding 321

For every length \(n\) and fixed integer threshold \(r\ge0\), the recurrence below counts permutations avoiding 321 by their number of adjacent drops greater than \(r\). It uses polynomial time in \(n\) at each fixed \(r\), without listing all the avoiders. The specialization at \(r=1\) is prior work; see [Elizalde–Rivera–Zhuang, Section 2.4](https://arxiv.org/html/2408.15111v2#S2.SS4).

## Proof and recurrence

Call a left-to-right maximum a record. The nonrecords of a permutation increase if and only if it avoids 321. Indeed, a decreasing pair of nonrecords has a larger entry to the left of the first, and the last two entries of a 321 occurrence are both nonrecords.

Start with maximum \(M=0\) and no pending values. To emit a new record \(M+d\le n\), place the skipped values \(M+1,\dots,M+d-1\) into the queue of pending values. To emit a nonrecord, remove the smallest pending value. This choice is forced: a smaller pending value emitted later would be another nonrecord, forming a decrease in the nonrecords. Conversely, every complete valid sequence of operations produces a permutation with increasing nonrecords, so the construction is bijective. A drop can only occur when a removal immediately follows a record.

At prefix length \(k\), give each state \((M,h,B,f)\) a polynomial in \(t\), where \(h\) is the number of pending values \(v\) with \(M-v>r\), \(B\) is the set of occupied lags \(M-v\) in \(\{1,\dots,r\}\), and \(f=1\) if the previous output was a record. Begin with weight 1 on \((0,0,\varnothing,0)\).

- **Remove a pending value.** If \(h>0\), decrement it and multiply by \(t^f\). If \(h=0\) and \(B\ne\varnothing\), delete its largest lag without a score. If both are empty, this move is unavailable. Set \(f=0\) after a removal.
- **Emit a record.** For each \(d\) with \(1\le d\le n-M\), shift each lag in \(B\) by \(d\). Move shifted lags greater than \(r\) into the counter, then add \(\max(0,d-1-r)\) to the counter and add the short skipped lags \(1,\dots,\min(r,d-1)\) to \(B\). Set \(M\leftarrow M+d\) and \(f=1\) without a score.

Sum the weights of the two states with \(M=n,h=0,B=\varnothing\) after \(n\) steps. Even though a state can stand for distinct queues, every removal selects the same type of value (old or the largest known lag), and every record changes their counts in the same way. Thus the weights can be added exactly. This also applies at \(r=0\), when \(B\) is always empty.

There are at most \(2(n+1)^2 2^r\) states per layer, \(n+1\) candidate transitions per state, and \(n+1\) coefficients per polynomial. This gives a polynomial-time coefficient computation for fixed \(r\). The coefficients have polynomial bit length because they are bounded by the number of partial permutations of length at most \(n\).

## Exact replay and scope

Run node verify_321.js. The replay compares 55 complete distributions through length nine with direct permutation enumeration. For example, the polynomial at \(n=6,r=2\) is \(42+69t+20t^2+t^3\).

This adds the singleton 321 to the [other four singleton cases](singletons.md). The singleton 123 is outside this result. The general Problem 4.3 is not claimed here. No Lean formalization or priority claim is included.
