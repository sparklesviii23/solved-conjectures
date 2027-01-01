"""Final certificate test for a fresh HS.33 full replay."""
import json
from pathlib import Path
import sys
import check


if __name__ == "__main__":
    if sys.argv[1:] != ["33"]:
        raise ValueError("expected row 33")
    events = json.loads(Path("events33.json").read_text())
    if events["word"] != "213"*34 or len(events["interior"]) != 101:
        raise ArithmeticError("wrong syzygy sequence")
    check.verify(Path("jet33.json"))
    print("PASS HS.33 validated ODE integration and KAM hypotheses")
