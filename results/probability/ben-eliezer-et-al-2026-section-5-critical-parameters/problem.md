# Critical parameters of the simple cumulative knowledge process

Omri Ben-Eliezer, Dan Mikulincer, Elchanan Mossel and Madhu Sudan, *Is This Correct? Let's Check!*, [version 3, Section 5, Critical parameters](https://arxiv.org/abs/2211.12301v3). See also Sections 1.2 and 2.1.

The root is initially active and conditionally false. All new vertices are conditionally true. At each step choose an active parent with weight one plus its number of active children. Attach one new child. With probability $p$ check the path from the child up to $k$ edges toward the root. If the check finds a conditionally false or previously removed vertex, remove the path up to and including the first such vertex. Removed vertices cannot give birth. The process stops if there are no active vertices.

For each fixed $k\ge5$, determine the critical $p_0(k)$ below which there is a positive probability of survival and above which extinction is almost sure.
