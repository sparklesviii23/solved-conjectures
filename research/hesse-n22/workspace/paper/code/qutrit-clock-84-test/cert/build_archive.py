"""Build the standalone certificate zip application with stable metadata."""

import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
START = '''import gzip
import json
import pkgutil

from certify_tube import verify as verify_tube
from verify_primal import verify as verify_primal
from verify_rescue import verify as verify_rescue
import verify_sub_hesse
from verify_theory import verify as verify_theory

print("84-clock exact certificate replay")
verify_theory()
verify_tube()
records = verify_primal()
for filename, name in [
    ("sub-hesse-dual.json.gz", "Certified sub-Hesse refined cluster"),
    ("partition-dual.json.gz", "Certified partition cluster"),
    ("reducible-dual.json.gz", "Certified near-reducible cluster"),
]:
    source = pkgutil.get_data(verify_sub_hesse.__name__, filename)
    witness = json.loads(gzip.decompress(source))
    same_center = [record for record in records if record["name"].startswith(name)]
    assert same_center
    for record in same_center:
        assert record["rays"] == witness["rays"]
        assert record["rays_denom"] == witness.get("rays_denom", witness["denom"])
        assert record["center_radius"] == witness["center_radius"]
        assert not record["exact_hesse"]
    print(name)
    verify_sub_hesse.verify_witness(witness)
verify_rescue()
print("All exact certificate checks passed.")
'''


def build_archive(archive_path):
    files = {
        "__main__.py": START.encode(),
        "verify_primal.py": (ROOT/"cert/verify_primal.py").read_bytes(),
        "primal.json.gz": (ROOT/"cert/primal.json.gz").read_bytes(),
        "verify_rescue.py": (ROOT/"cert/verify_rescue.py").read_bytes(),
        "rescue.json.gz": (ROOT/"cert/rescue.json.gz").read_bytes(),
        "verify_sub_hesse.py": (ROOT/"search/verify_sub_hesse.py").read_bytes(),
        "sub-hesse-dual.json.gz": (ROOT/"search/sub-hesse-dual.json.gz").read_bytes(),
        "partition-dual.json.gz": (ROOT/"search/partition-dual.json.gz").read_bytes(),
        "reducible-dual.json.gz": (ROOT/"search/reducible-dual.json.gz").read_bytes(),
        "verify_theory.py": (ROOT/"theory/verify_theory.py").read_bytes(),
        "certify_tube.py": (ROOT/"theory/certify_tube.py").read_bytes(),
    }
    with ZipFile(archive_path, "w", compression=ZIP_DEFLATED) as archive:
        for name, content in files.items():
            archive.writestr(ZipInfo(name), content, compress_type=ZIP_DEFLATED)


def replay(archive_path):
    version = subprocess.check_output([sys.executable, "--version"], text=True).strip()
    with tempfile.TemporaryDirectory(prefix="verify-clock-84-") as workdir:
        assert not list(Path(workdir).iterdir())
        process = subprocess.run([sys.executable, "-IS", str(archive_path)], cwd=workdir,
                                 text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        assert not list(Path(workdir).iterdir())
    transcript = (
        f"{version}\narchive SHA-256 {sha256(archive_path.read_bytes()).hexdigest()}\n"
        f"Working directory empty before and after replay\n"
        f"$ python3 -IS {archive_path}\n{process.stdout}exit status {process.returncode}\n"
    )
    archive_path.with_name("replay.txt").write_text(transcript)
    print(transcript, end="")
    process.check_returncode()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    path = ROOT/"verify_clock_84.pyz"
    build_archive(path)
    if args.replay:
        replay(path)
