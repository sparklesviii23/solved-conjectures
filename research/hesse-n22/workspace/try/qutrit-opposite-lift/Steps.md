# Searches beyond 38151/50000

The direct floating fit at .76304 stopped at iteration 58 with negative best objective ([log](h76304.log)). At .76303, starting from the .76301 numerical projection did not recover comparably small residuals ([log](cont03.log)). A different projection in coordinates that whiten each positive cone also failed to approach the required accuracy at .76305 ([log](dr05.log)). In the latter calculation, some projection paths increased the residual by orders of magnitude.

These numerical failures give no upper bound. The [exact 38151/50000 result](Visibility.md) remains in force. Recreate the .76301 seed and environment as described there before running

~~~sh
. ./env.sh
python -u continuation.py .76303 h76301_i1.npz
SAVE=h76304 IT=59 TOL=2e-8 python -u search.py .76304
python -u metric.py .76305
~~~
