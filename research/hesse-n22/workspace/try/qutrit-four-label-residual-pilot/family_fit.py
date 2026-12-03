"""Fit rational mixtures at nine centers. All solver results are float."""
from fractions import Fraction as F
import json

from family_verify import HERE, LABELS, LEFT, RIGHT, family_rays
from fit import fit_rays

if __name__ == "__main__":
    records = []
    for i in range(9):
        t = LEFT + (RIGHT - LEFT) * F(i, 8)
        data, margin = fit_rays(family_rays(t), LABELS)
        data["t"] = [t.numerator, t.denominator]
        records.append(data)
        print(f"float t={t}: margin {margin:.8f}, blocks {len(data['blocks'])}")
    (HERE / "family_certificates.json").write_text(json.dumps(records, indent=2) + "\n")
