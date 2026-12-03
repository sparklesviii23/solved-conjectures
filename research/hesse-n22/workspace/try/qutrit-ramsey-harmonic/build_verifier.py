"""Build verify_ramsey_harmonic.pyz: standard-library replay of every exact check in this folder."""
import zipfile, hashlib
from pathlib import Path
here = Path(__file__).resolve().parent
arch = here.parent / "qutrit-clock-84-test" / "cert"
members = {
    "verify_ramsey.py": here / "ramsey" / "verify_ramsey.py",
    "verify_harmonic.py": here / "harmonic" / "verify_harmonic.py",
    "verify_bloch.py": here / "libraries" / "verify_bloch.py",
    "verify_120.py": here / "libraries" / "verify_120.py",
    "verify_primal.py": arch / "verify_primal.py",          # archived exact-arithmetic helpers, copied unchanged
}
certs = sorted(p for p in (here / "libraries").glob("*-120-dual.json.gz"))
main = '''import gzip, json, pkgutil, runpy
for name in ("verify_ramsey", "verify_harmonic", "verify_bloch"):
    print("==", name)
    runpy.run_module(name, run_name="__main__")
import verify_120
for cert in %r:
    print("== verify_120", cert)
    verify_120.verify_120(json.loads(gzip.decompress(pkgutil.get_data("verify_120", cert))))
print("ALL REPLAYS PASSED")
''' % [c.name for c in certs]
out = here / "verify_ramsey_harmonic.pyz"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for name, path in members.items():
        z.writestr(zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0)), path.read_bytes())
    for c in certs:
        z.writestr(zipfile.ZipInfo(c.name, (2026, 1, 1, 0, 0, 0)), c.read_bytes())
    z.writestr(zipfile.ZipInfo("__main__.py", (2026, 1, 1, 0, 0, 0)), main)
print(out.name, hashlib.sha256(out.read_bytes()).hexdigest(), [c.name for c in certs])
