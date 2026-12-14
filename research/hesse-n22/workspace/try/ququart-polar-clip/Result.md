# Tests beyond 0.627

**Negative floating searches.** The [exact 0.627 proof](../ququart-tilt-polar/Result.md) uses the tangent at $c=0.268$ to $a^2/(a+A s_i+B s_j)$. Refining grids on the middle bands still left negative margins at 0.628 in [a trial with two alternative slopes](../ququart-tilt-polar/focus.log). The corrected tangent also permits a zero cutoff
$$
 \frac{a}{s_j}\le\frac{c(B+A r)}{2-c}
$$
where $r$ is the smallest admissible pivot-to-partner price ratio on the cell. At and below this threshold the tangent is nonpositive, so zero is a valid improvement. I added the corresponding clipped lower bound to the local pair trials, inserting both new breakpoints into the vertex list and keeping the original tangent on intervals that cross them. [Several margins remained negative at 0.630](test.log). These searches may terminate the LP early when the restricted margin is already negative. This is diagnostic only. The inherited exact verifier is used for domain routines, and does not check the clipped correction.

Replay with NumPy, SciPy and highspy.

~~~sh
python -u mid.py .630 .268
cd ../ququart-tilt-polar
python -u focus.py .628 .282 .255
~~~
