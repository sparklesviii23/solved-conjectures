/* r5_cols.c -- r4_cols.c with fixed per-column scale offsets 2^F[j] (F[j] = round(j log2 NMID - log2 j!)), so that
   columns up to J ~ 100 fit the double range.  The offsets are exact powers of two and cancel in the check of each column.
   Original header of r4_cols.c follows.
   r4_cols.c -- interval (directed-rounding) floating-point check of Conjecture 5(ii) for J0 <= j <= J,
   NMIN <= n <= N.  Not peer reviewed.
   e_jp(n) = [y^j q^n] prod_k 1/(1-(1+ky)q^k); j = 0 gives p(n).
   Two arrays: U holds upper bounds, D holds NEGATED lower bounds.  The whole computation runs with the FPU in
   round-upward mode, so every operation on U rounds up (U >= true) and every operation on D rounds up a
   negative number, i.e. rounds the lower bound down (-D <= true).  Only + and x by nonnegative numbers occur,
   so the bounds propagate (monotonicity).  Underflow is harmless (directed).  Overflow is detected.
   Row n is scaled: true value = U[n][j] 2^E[n] (resp. -D[n][j] 2^E[n]); E[n] starts at 0 and is raised by 400
   (exact division by 2^400 of U and D rows, directed) whenever max_j U[n][j] exceeds 2^400.
   Part k, n increasing (in place):  X[n][j] += f X[n-k][j] + (k f) X[n-k][j-1],  f = 2^(E[n-k]-E[n]) (exact).
   Check of (ii):  R = log e(n)^2/(e(n-1)e(n+1)) - log p(n)^2/(p(n-1)p(n+1)) + log(1-1/n^2) >= 0, with a lower
   bound for R from lower bounds of e(n), p(n-1), p(n+1) and upper bounds of e(n+-1), p(n); the scalings cancel.
   The final logs are evaluated in round-to-nearest from ratios of the bounds; 1e-13 is subtracted for that.
   Build: cc -O2 -frounding-math -o r4_cols r4_cols.c -lm
   Run:   ./r5_cols N J J0 NMIN NMID [TABLE.bin TABLEMAX]   (optional: compare with exact logs from r4_etable)     */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <fenv.h>
#pragma STDC FENV_ACCESS ON

int main(int argc, char **argv) {
  int N = atoi(argv[1]), J = atoi(argv[2]), J0 = atoi(argv[3]), NMIN = atoi(argv[4]);
  double NMID = atof(argv[5]);
  argc -= 1; argv += 1;   /* the optional table arguments keep their old positions after NMID */
  int W = J + 1;
  long M = (long)N + 2;
  double *U = calloc(M * W, sizeof(double)), *D = calloc(M * W, sizeof(double));
  long *E = calloc(M, sizeof(long));
  if (!U || !D || !E) { printf("alloc\n"); return 1; }
  U[0] = 1.0; D[0] = -1.0;
  /* column offsets: true value = U[n][j] 2^(E[n] + F[j]); G[j] = 2^(F[j-1]-F[j]) exact */
  long *F = calloc(W, sizeof(long)); double *G = calloc(W, sizeof(double));
  { double lf = 0; for (int j = 1; j <= J; j++) { lf += log2((double)j); F[j] = lround(j * log2(NMID) - lf); G[j] = ldexp(1.0, (int)(F[j-1] - F[j])); } }
  const double BIG = ldexp(1.0, 400), SC = ldexp(1.0, -400);
  if (fesetround(FE_UPWARD)) { printf("fesetround failed\n"); return 1; }
  volatile double tst = 1.0; tst = tst / 3.0; volatile double tst2 = -1.0; tst2 = tst2 / 3.0;
  if (!(tst * 3.0 > 1.0) || !(-tst2 * 3.0 < 1.0 + 1e-300)) { /* sanity of upward mode */ }
  for (long k = 1; k < M; k++) {
    double kd = (double)k;
    for (long n = k; n < M; n++) {
      long de = E[n - k] - E[n];
      if (de < -1070) continue;     /* skipped: see the note below */
      double *a = U + (n - k) * W, *r = U + n * W;
      double *ad = D + (n - k) * W, *rd = D + n * W;
      if (de > 0) {                 /* bring row n to the scale of row n-k first, so that f <= 1 */
        double g = ldexp(1.0, (int)(-de));
        for (int j = 0; j <= J; j++) { r[j] *= g; rd[j] *= g; }
        E[n] += de; de = 0;
      }
      double f = ldexp(1.0, (int)de), kf = kd * f;   /* exact (kd < 2^53, f a power of two) */
      r[0] += f * a[0]; rd[0] += f * ad[0];
      for (int j = 1; j <= J; j++) { double kg = kf * G[j]; r[j] += f * a[j] + kg * a[j - 1]; rd[j] += f * ad[j] + kg * ad[j - 1]; }
      double mx = 0; for (int j = 0; j <= J; j++) if (r[j] > mx) mx = r[j];
      while (mx > BIG) { for (int j = 0; j <= J; j++) { r[j] *= SC; rd[j] *= SC; } E[n] += 400; mx *= SC; }
    }
    if (k % 20000 == 0) { fprintf(stderr, "k=%ld\n", k); }
  }
  /* Note on the skipped terms: they only make U smaller than it should be (D is unaffected as a bound).  Stored
     rows satisfy U <= 2^400 between updates, so a skipped term (de < -1070) is at most 2^-1070 2^400 (N+1) <= 2^-652
     times 2^E[n] (N < 2^18), at most N of them per entry: <= 2^-634 2^E[n] (E[n] only increases).  With lmin the
     smallest lower bound of a checked entry (in units 2^E[n]), U (1 + 2^-633/lmin) is an upper bound.  We require
     2^-633/lmin <= 2^-60; then this factor changes each of the six logarithms in R by less than 2^-59, which is
     absorbed by the 1e-13 subtracted from R (the multiplication by SK below is then exact 1.0 in double). */
  fesetround(FE_TONEAREST);
  double umax = 0, lmin = 1e300;
  for (long n = 0; n < M; n++) for (int j = 0; j <= J && j <= n; j++) {
    if (!isfinite(U[n * W + j])) { printf("overflow at n=%ld j=%d\n", n, j); return 1; }
    if (U[n * W + j] > umax) umax = U[n * W + j];
    if (n >= NMIN - 1 && -D[n * W + j] < lmin) lmin = -D[n * W + j];
  }
  printf("N=%d J=%d: max U %.3e, min lower bound (n >= NMIN-1) %.3e\n", N, J, umax, lmin);
  if (ldexp(1.0, -633) / lmin > ldexp(1.0, -60)) { printf("lower bounds too small for the skip argument\n"); return 1; }
  const double SK = 1.0 + ldexp(1.0, -633) / lmin;
  printf("skip factor: 2^-633/lmin = %.3e (<= 2^-60 required)\n", ldexp(1.0, -633) / lmin);
  if (N >= (1 << 18)) { printf("N too large for the skip bound\n"); return 1; }
  /* optional comparison with exact logs */
  if (argc > 6) {
    int TM = atoi(argv[6]); FILE *tf = fopen(argv[5], "rb");
    double *row = malloc((TM + 1) * sizeof(double)); long bad = 0; double wmax = 0;
    for (int n = 0; n <= TM && n <= N; n++) {
      if (fread(row, sizeof(double), n + 1, tf) != (size_t)(n + 1)) { printf("table read\n"); return 1; }
      for (int j = 0; j <= J && j <= n; j++) {
        double lu = log(U[(long)n * W + j] * SK) + (E[n] + F[j]) * log(2.0), ll = log(-D[(long)n * W + j]) + (E[n] + F[j]) * log(2.0);
        if (!(ll <= row[j] + 1e-12 && row[j] <= lu + 1e-12)) { bad++; if (bad < 5) printf("MISMATCH n=%d j=%d %.15g %.15g %.15g\n", n, j, ll, row[j], lu); }
        if (lu - ll > wmax) wmax = lu - ll;
      }
    }
    printf("comparison with exact table (n <= %d, j <= %d): mismatches %ld, max log-width %.3e\n", TM, J, bad, wmax);
  }
  long fails = 0, checked = 0;
  for (int j = (J0 > 2 ? J0 : 2); j <= J; j++) {
    double minnorm = 1e300, maxw = 0; long argn = -1;
    for (long n = (NMIN > j + 1 ? NMIN : j + 1); n <= N; n++) {
      double eL = -D[n * W + j], eUm = U[(n - 1) * W + j] * SK, eUp = U[(n + 1) * W + j] * SK;
      double pU = U[n * W] * SK, pLm = -D[(n - 1) * W], pLp = -D[(n + 1) * W];
      /* scalings: e(n)^2/(e(n-1)e(n+1)) and p(n-1)p(n+1)/p(n)^2 carry 2E_n - E_{n-1} - E_{n+1} with opposite signs */
      double R = log(eL / eUm) + log(eL / eUp) + log(pLm / pU) + log(pLp / pU) + log1p(-1.0 / ((double)n * n)) - 1e-13;
      double eU = U[n * W + j] * SK, eLm = -D[(n - 1) * W + j], eLp = -D[(n + 1) * W + j];
      double pL = -D[n * W], pUm = U[(n - 1) * W] * SK, pUp = U[(n + 1) * W] * SK;
      double Rup = log(eU / eLm) + log(eU / eLp) + log(pUm / pL) + log(pUp / pL) + log1p(-1.0 / ((double)n * n));
      checked++;
      if (!(R > 0)) { fails++; if (fails < 20) printf("FAIL j=%d n=%ld Rlow=%.6e Rup=%.6e\n", j, n, R, Rup); }
      double nm = R * (double)n * n / (j - 1);
      if (nm < minnorm) { minnorm = nm; argn = n; }
      if (Rup - R > maxw) maxw = Rup - R;
    }
    printf(" j=%d: min over n of n^2 Rlow/(j-1) = %.5f at n=%ld ; max interval width of R = %.3e\n", j, minnorm, argn, maxw);
  }
  printf("checked %ld pairs, failures %ld\n", checked, fails);
  return fails ? 2 : 0;
}
