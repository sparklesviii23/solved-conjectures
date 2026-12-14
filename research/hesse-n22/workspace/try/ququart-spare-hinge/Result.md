# Clipping the linearized rotation gain

**Unsuccessful floating search at 5/8.** Starting with the [0.620 inequalities](../ququart-spare-turn/Result.md), one can replace $2c a-c^2 D$ by its positive part. Here $D=1.32s_i+1.75s_j$ for pivot $i$. Use the smallest price ratio in each cell to get a fixed cutoff on $a/s_j$, insert it among the vertices, and add the correction where it is valid. In these tests I forgo the correction on a vertex interval touching or crossing the threshold. This preserves a lower bound.

In [two subdivisions](new2.log) and [five subdivisions](new5.log), some trial bands still have negative margins. This is a result about these LP searches, with no upper bound on visibility. No table from this experiment is used as a proof. The inherited verifier serves as a source of the pair domain only.

With NumPy, SciPy and highspy, run

~~~sh
sed 's/from fit4 import/from half import/' deep.py | python -u - .625 .14 .165
python -u deep.py .625 .14
~~~
