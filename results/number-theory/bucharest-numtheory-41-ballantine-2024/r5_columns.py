# r5_columns.py -- runs the Theorem S certificate r5_cert.py on a list of columns (0, s_b] (s_b = c/sqrt(N'_b - 1/24))
# and records, for each column, the largest beta_c such that every box of (0, beta_c] passed.  Output: r5_columns.out
# (lines: N'_b  KD  s_b  beta_c  max a/beta upper bound).  Replay: python -I r5_columns.py   (about 15 min, single process)
import subprocess, sys, re, math
PY = sys.executable
cols = [(6000, 10), (7000, 12), (8000, 12), (10000, 12), (12000, 12), (15000, 12), (20000, 16), (25000, 16), (30000, 16),
        (40000, 16), (50000, 16), (70000, 16), (100000, 16), (150000, 16), (200000, 16), (300000, 16), (500000, 16),
        (1000000, 16), (3000000, 16), (10000000, 16), (100000000, 16)]
out = open('r5_columns.out', 'w')
for N, KD in cols:
    r = subprocess.run([PY, '-I', 'r5_cert.py', str(N), '1.2', '0.01', str(KD)], capture_output=True, text=True)
    log = r.stdout
    open('r5_cert_%d.log' % N, 'w').write(log + r.stderr)
    m = re.search(r"RESULT column N'_b=\S+ beta in \(0, ([0-9.]+)\]: (\d+) boxes", log)
    sb = re.search(r"s_b = ([0-9.e-]+)", log).group(1)
    at = float(re.search(r"ATMAX ([0-9.]+)", log).group(1))
    beta = float(m.group(1)) if m else 0.0
    line = "%d %d %s %.6f %.6f" % (N, KD, sb, beta, at)
    print(line); sys.stdout.flush(); out.write(line + "\n"); out.flush()
