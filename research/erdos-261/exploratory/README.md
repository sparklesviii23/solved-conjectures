# Exploratory files

These are earlier experiments and intermediate logs for [Erdős 261(ii)](../README.md). Their inclusion preserves the research history. They are outside the main verification suite.

* The files beginning with 261mult, 261interval and 261cert explore repetitions and small certificates. See [the final multiplicity-three construction](../trades.md).
* The files beginning with 261Q, 261hhat, 261mom and 261hmin explore moments and frequencies. The [divided-differences draft](divided-differences-draft.md) is incomplete. See the [endpoint estimate](../endpoint_order.md) for the later argument.
* Other scripts test recurrence paths, powers, signed sums, examples and search bounds. The text files and table are intermediate outputs. The [main checks](../python-checks.txt) and [ten-billion calculation](../ten_billion.md) document the finished finite tests.

Some exploratory scripts depend on other scripts in this directory. Run them from this directory if needed. The numerical Fourier experiment in 261hhat.py uses NumPy. Several searches can use significant time or memory. Intermediate logs can end before a full run completed.
