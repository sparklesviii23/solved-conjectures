"""Summarise logs/*.log written by compare.py into a markdown table (printed to stdout)."""
import os, glob, ast
here = os.path.dirname(os.path.abspath(__file__))
print("| quiver | arrows | graded pieces n checked | box | largest basis | all match |")
print("|---|---|---|---|---|---|")
for f in sorted(glob.glob(os.path.join(here, "logs", "*.log"))):
    name = os.path.basename(f)[:-4]
    if name.startswith("check"):
        continue
    lines = open(f).read().splitlines()
    if not lines or not lines[0].startswith("# quiver"):
        continue
    arrows = lines[0].split("arrows ")[1]
    rows = [l for l in lines if l.startswith("(")]
    ns = [ast.literal_eval(l.split(" | ")[0]) for l in rows]
    box = tuple(max(n[i] for n in ns) for i in range(len(ns[0]))) if ns else ()
    nb = max(int(l.split(" | ")[6]) for l in rows) if rows else 0
    status = lines[-1] if lines[-1] in ("ALL MATCH", "MISMATCH FOUND") else "incomplete"
    print(f"| {name} | {arrows} | {len(rows)} | {box} | {nb} | {status} |")


def detail(name):
    """compact per-degree table for one log: n | A_Q,n(1) | Exp coeff | dim B0"""
    lines = open(os.path.join(here, "logs", name + ".log")).read().splitlines()
    rows = [l.split(" | ") for l in lines if l.startswith("(")]
    print(f"\n**{name}** {lines[0].split(': ',1)[1]}\n")
    print("| n | A_Q,n(t) | A_Q,n(1) | [z^n] Exp | dim B0 (two specialisations) |")
    print("|---|---|---|---|---|")
    for r in rows:
        print(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]}, {r[5]} |")


if __name__ == "__main__":
    import sys
    for nm in sys.argv[1:]:
        detail(nm)
