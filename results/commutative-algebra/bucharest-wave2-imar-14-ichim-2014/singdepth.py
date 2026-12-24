# Cross-check depth(S/I_D) of sdm (Hochster's formula, ranks mod p) against Singular (char 0, homolog.lib depth).
# Usage: python -I singdepth.py complexes.in   (lines "n facet_hex ...")
import sys, subprocess, os
SING = "Singular"
lines = [l.split('#')[0].strip() for l in open(sys.argv[1]) if l.strip()]
mine = subprocess.run([os.path.join(os.path.dirname(os.path.abspath(__file__)), "sdm"), "depth"], input="\n".join(lines) + "\n", capture_output=True, text=True).stdout.split()
def mingens(n, fac):
    D = set()
    for f in fac:
        s = f
        while True:
            D.add(s)
            if s == 0: break
            s = (s - 1) & f
    U = [s for s in range(1 << n) if s not in D]
    return [s for s in U if all((s & ~(1 << v)) in D for v in range(n) if s >> v & 1)]
prog = ['LIB "homolog.lib";']
for l in lines:
    a = l.split(); n = int(a[0]); fac = [int(x, 16) for x in a[1:]]
    g = mingens(n, fac)
    prog.append("ring r=0,(x(1..%d)),dp;" % n)
    prog.append("ideal I = %s;" % ",".join("*".join("x(%d)" % (v + 1) for v in range(n) if s >> v & 1) for s in g))
    prog.append('print(depth(module(I)));')
    prog.append("kill r;")
prog.append("quit;")
out = subprocess.run([SING, "-q"], input="\n".join(prog) + "\n", capture_output=True, text=True).stdout.split()
bad = [(i, mine[i], out[i]) for i in range(len(lines)) if mine[i] != out[i]]
print("complexes %d  agree %d  disagree %d" % (len(lines), len(lines) - len(bad), len(bad)))
for b in bad[:10]: print("DISAGREE line", b[0], "sdm", b[1], "Singular", b[2], lines[b[0]])
