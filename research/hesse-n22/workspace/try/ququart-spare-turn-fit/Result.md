# Adjusting the ternary measurement before rotating

**Negative floating result for 5/8.** I optimized three variants of the ternary simulator and tried them with the [0.620 joint rotation](../ququart-spare-turn/Result.md) at the higher visibility. The rounded simulator parameters individually pass exact positivity checks at orders 0, 1, 2 and 3. See [check 0](check0.log), [check 1](check1.log) and [check 2](check2.log). These checks concern only the simulators.

[The LP diagnostics](test.log) show negative candidate margins on several middle bands and positive margins above them. Early exit at a negative restricted margin is enabled. No complete visibility certificate comes from these trials. This cannot exclude other choices of parameters or other strategies.

Run **sh work.sh** with NumPy, SciPy and highspy to regenerate the discovery runs and checks. This overwrites star and check logs in the working directory. To repeat only the exact parameter checks against the saved search output, run

~~~sh
for i in 0 1 2; do python3 choose.py "star$i"; done
~~~
