# Run r2_ext.py on a list of (R0, components) cases sequentially with a time limit each; log one line per case.
import subprocess, sys, time
PY = sys.executable
s2 = 'sqrt(2)'
def rep(x, k): return ','.join([x] * k)
CASES = {
 'b1': [
  ('ISxIS', '4'), ('ISxIS', rep('2', 4)), ('ISxIS', rep('2*'+s2, 2)), ('ISxIS', rep(s2, 8)),
  ('ISxIS', rep('1', 4) + ',' + rep(s2, 4) + ',2'), ('ISxIS', rep('2', 2) + ',' + rep(s2, 4)),
  ('ISxIS', '2*'+s2 + ',' + rep(s2, 4)), ('ISxIS', '2*'+s2 + ',2,2'),
  ('TY22xZ2', '4'), ('TY22xZ2', rep('2', 4)), ('TY22xZ2', rep('2*'+s2, 2)), ('TY22xZ2', rep(s2, 8)),
  ('TY22xZ2', rep('1', 8) + ',2,2'), ('TY22xZ2', rep('2', 2) + ',' + rep(s2, 4)),
  ('TY22xZ2', '2*'+s2 + ',' + rep(s2, 4)), ('TY22xZ2', '2*'+s2 + ',2,2'),
  ('TY4xZ2', rep('2', 4)), ('TY4xZ2', rep(s2, 8)), ('TY4xZ2', rep('2', 2) + ',' + rep(s2, 4)),
 ],
}
if __name__ == '__main__':
    tl = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    for r0, comps in CASES[sys.argv[1]]:
        t = time.time()
        try:
            out = subprocess.run([PY, '-I', 'r2_ext.py', r0, comps], capture_output=True, text=True, timeout=tl,
                                 cwd='.')
            lines = out.stdout.strip().splitlines()
            flag = [l for l in lines if 'NON-RN' in l or l.startswith('ring')]
            res = (lines[-1] if lines else 'ERR ' + out.stderr.strip().splitlines()[-1][:200])
        except subprocess.TimeoutExpired:
            res = 'TIMEOUT'; flag = []
        print('%-8s %-40s %6.1fs %s' % (r0, comps, time.time() - t, res), flush=True)
        for l in flag[:3]: print('   ', l[:2000], flush=True)
