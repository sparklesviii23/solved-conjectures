"""Build the standalone exact replay from the current certificate files."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


MAIN = r'''
import gzip
import json
import sys
from fractions import Fraction
from pathlib import Path
from zipfile import ZipFile

from exact_candidate import verify_candidate

if not __debug__:
    raise SystemExit("Assertions must be enabled. Run with python3 -IS.")

if len(sys.argv) > 1:
    if len(sys.argv) != 2:
        raise SystemExit("Pass exactly one optional JSON or JSON.GZ candidate fixture.")
    source = Path(sys.argv[1])
    raw = source.read_bytes()
    if source.suffix == ".gz":
        raw = gzip.decompress(raw)
    lower, upper = verify_candidate(json.loads(raw))
    print(f"Certified visibility bracket: [{lower}, {upper}]")
    if upper < Fraction(78233, 100000):
        print("Certified strict ququart refutation.")
    raise SystemExit(0)

import hesse_landmark
from binary_exact import scores as verify_binary, verify_violation
from certify_structured import verify_record
from mixed_extremal import verify as verify_mixed_extremal
from rotations_exact import verify as verify_rotations, verify_tetra as verify_tetra_rotations
from sic4_exact import verify as verify_sic4
from tetra_landmarks import verify as verify_tetra
from transport import verify as verify_transport

with ZipFile(sys.argv[0]) as archive:
    def load(name):
        return json.loads(gzip.decompress(archive.read(name)))

    for path in sorted(name for name in archive.namelist() if name.endswith("-binary.json")):
        proof = json.loads(archive.read(path))
        expected = tuple(Fraction(x) for x in proof["bracket"])
        actual = verify_binary(proof["witness"], proof["spectra"])
        assert actual == expected
        if "violation" in proof:
            margin = verify_violation(proof["witness"], proof["violation"])
            print(f"{Path(path).stem}: exact violating basis exceeds pool cap by {float(margin):.10g}.")
        print(f"{Path(path).stem}: exact two-label support [{float(actual[0]):.11f}, {float(actual[1]):.11f}]")
    verify_tetra()
    verify_sic4(load("fixtures/sic4-exact.json.gz"))
    verify_transport()
    verify_rotations(load("fixtures/rotation-simulators.json.gz"))
    tetra_rotations = load("fixtures/tetra-rotation-simulators.json.gz")
    verify_tetra_rotations(tetra_rotations)
    verify_mixed_extremal(tetra_rotations)
    fixtures = sorted(path for path in archive.namelist() if path.startswith("fixtures/structured/"))
    assert fixtures
    for path in fixtures:
        verify_record(load(path), Path(path))
    lower, _ = verify_candidate(load("fixtures/split-hesse-primal.json.gz"))
    print(f"Additional split-Hesse primal: visibility {lower}.")
print("All bundled exact certificates verified.")
'''


def build():
    cert = Path(__file__).resolve().parent
    root = cert.parent
    families = root / "families"
    archive = root / "verify_ququart_hunt.pyz"
    files = {
        "__main__.py": MAIN.encode(),
        "mixed_extremal.py": (root / "search" / "mixed-exact" / "mixed_extremal.py").read_bytes(),
        "notes/Exact-threshold.md": (root.parent / "Exact-threshold.md").read_bytes(),
    }
    for name in ("hesse_landmark", "tetra_landmarks", "exact_candidate",
                 "sic4_exact", "transport", "rotations_exact", "binary_exact"):
        path = cert / f"{name}.py"
        files[path.name] = path.read_bytes()
    for name in ("rational_frame", "verify_structure", "certify_structured"):
        path = families / f"{name}.py"
        files[path.name] = path.read_bytes()
    for name in ("sic4-exact", "rotation-simulators", "tetra-rotation-simulators", "split-hesse-primal"):
        path = cert / f"{name}.json.gz"
        files[f"fixtures/{path.name}"] = path.read_bytes()
    for path in sorted((families / "exact").glob("*.json.gz")):
        files[f"fixtures/structured/{path.name}"] = path.read_bytes()
    for path in (cert / "Calibration.md", cert / "Audit.md"):
        files[f"notes/{path.name}"] = path.read_bytes()
    audit_files = [*cert.glob("*-adversarial.json"), *cert.glob("*-binary.json")]
    for path in sorted(audit_files):
        files[f"audit/{path.name}"] = path.read_bytes()
    with ZipFile(archive, "w") as file:
        for name, content in sorted(files.items()):
            file.writestr(ZipInfo(name), content, compress_type=ZIP_DEFLATED)
    print(archive)


if __name__ == "__main__":
    build()
