"""Adversarial controls for the report verifier. The job records stay read-only."""

import tempfile
import unittest
from collections import Counter
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch

import collect
from collect import PLAN, ROOT, read
from decisions import history
from fitted import verify_design
from range_results import obstruction

from range_study import check as verify_range


class Evidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.accept = read(PLAN / "acceptance.json")
        cls.public = read(PLAN / "public.json")
        cls.design = read(PLAN / "design.json")
        cls.ref = read(ROOT / "locked-m4/parity.json")["payload"]
        cls.comparison = read(ROOT / "locked-l4/parity.json")["payload"]
        cls.runs = [
            read(ROOT / f"locked-public-l4/R1_{s}.json")["payload"]
            for s in cls.accept["training"]["seeds"]
        ]

    def seeds(self, values):
        return collect.collect_seeds("L4_R1", values, self.accept, self.design, self.public)

    def test_numeric_input(self):
        with tempfile.TemporaryDirectory() as folder:
            f = Path(folder) / "record.json"
            for value in ("NaN", "Infinity", "-Infinity", "1e900", "-1e900", '{"q":0,"q":1}'):
                f.write_text(value)
                with self.subTest(value=value), self.assertRaises(ValueError):
                    read(f)

    def test_incomplete_parity(self):
        data = deepcopy(self.comparison)
        data["rows"].pop(next(iter(data["rows"])))
        with self.assertRaises(ValueError):
            collect.check_parity(data, self.accept, self.ref)

    def test_false_bytes(self):
        data = deepcopy(self.comparison)
        row = next(iter(data["rows"].values()))["cross"]
        row.update(identical=True, different=[])
        with self.assertRaises(ValueError):
            collect.check_parity(data, self.accept, self.ref)

    def test_wrong_parameter_signature(self):
        data = deepcopy(self.comparison)
        data["weights_sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            collect.check_parity(data, self.accept, self.ref)

    def test_non_strict_boundary(self):
        data = deepcopy(self.comparison)
        row = next(iter(data["rows"].values()))["cross"]
        row["outputs"]["X"] = self.accept["parity"]["relative_error_strict"]
        with self.assertRaises(ValueError):
            collect.check_parity(data, self.accept, self.ref)

    def test_removed_derivative(self):
        data = deepcopy(self.comparison)
        gradients = next(iter(data["rows"].values()))["cross"]["gradients"]
        gradients.pop(next(iter(gradients)))
        with self.assertRaises(ValueError):
            collect.check_parity(data, self.accept, self.ref)

    def test_discrete_mismatch(self):
        data = deepcopy(self.comparison)
        row = next(iter(data["rows"].values()))["cross"]
        row["outputs"]["edge_mask"] = 1.0
        with self.assertRaises(ValueError):
            collect.check_parity(data, self.accept, self.ref)

    def test_stale_selection(self):
        runs = deepcopy(self.runs)
        runs[0]["best_step"] = -1
        with self.assertRaises(ValueError):
            self.seeds(runs)

    def test_short_budget(self):
        runs = deepcopy(self.runs)
        runs[1]["seconds"] = runs[1]["budget"] - 0.01
        with self.assertRaises(ValueError):
            self.seeds(runs)

    def test_inconsistent_mean_clock(self):
        runs = deepcopy(self.runs)
        values = next(iter(runs[0]["timings"]["by_order"].values()))
        values["mean_ms"] *= 1.1
        with self.assertRaises(ValueError):
            self.seeds(runs)

    def test_wrong_split(self):
        runs = deepcopy(self.runs)
        runs[-1]["split"] = "val"
        with self.assertRaises(ValueError):
            self.seeds(runs)

    def test_removed_case(self):
        runs = deepcopy(self.runs)
        runs[0]["rows"].pop()
        with self.assertRaises(ValueError):
            self.seeds(runs)

    def test_invalid_contact_counts(self):
        for key in ("pairs", "hits", "called"):
            runs = deepcopy(self.runs)
            runs[0]["rows"][0][key] += 10**6
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.seeds(runs)

    def test_wrong_replay_score(self):
        runs = deepcopy(self.runs)
        runs[0]["validation_controls"]["full"][0]["agreement"] += 0.01
        with self.assertRaises(ValueError):
            self.seeds(runs)

    def test_undefined_precision(self):
        rows = deepcopy(self.runs[0]["rows"])
        for row in rows:
            row["called"] = row["hits"] = 0
        summary = collect.metrics("R1", rows)
        self.assertIsNone(summary["precision"])
        self.assertEqual(summary["contacts"], 0)

    def test_missing_case_is_not_zero(self):
        q = collect.summary([0.125, None, 0.25])
        self.assertIsNone(q["mean"])
        self.assertIsNone(q["sd"])

    def test_time_fit(self):
        rows = [{"N": k, "duration": 2 * k**1.25} for k in (64, 128, 256, 512)]
        rows.append({"N": 1024})
        fit = collect.fit(rows, "duration", 128)
        self.assertEqual(fit["orders"], [128, 256, 512])
        self.assertAlmostEqual(fit["slope"], 1.25)
        self.assertAlmostEqual(fit["r2"], 1.0)
        self.assertIsNone(collect.fit(rows, "duration", 512))

    def test_charge_controls(self):
        source = ROOT / "modal_ledger.json"
        for key in ("duplicate", "price", "remaining", "containers", "parallel"):
            live = read(source)
            if key == "duplicate":
                live["jobs"].append(deepcopy(live["jobs"][0]))
            if key == "price":
                live["jobs"][0]["billed_usd"] = "0.0"
            if key == "containers":
                live["jobs"][0]["containers_after"] = 1
            if key == "parallel":
                live["jobs"][0]["workers"] = 2

            def modified(p, actual=live, option=key):
                if p == source:
                    return actual
                value = read(p)
                return value

            limits = deepcopy(self.accept)
            if key == "remaining":
                limits["systems"]["modal_total_usd"] = 0
            with (
                self.subTest(key=key),
                patch.object(collect, "read", modified),
                self.assertRaises(ValueError),
            ):
                collect.ledger(limits, partial=True)

    def test_pending_public_reservation(self):
        source = ROOT / "modal_ledger.json"
        live = read(source)
        item = next(j for j in live["jobs"] if j.get("phase") == "locked-range-l4")
        item["billed_usd"] = None
        item["reserve"] = str(self.accept["systems"]["modal_public_usd"])
        ceiling = deepcopy(self.accept)
        ceiling["systems"]["modal_total_usd"] = live["cap_usd"] = 100
        with (
            patch.object(collect, "read", lambda p: live if p == source else read(p)),
            self.assertRaisesRegex(ValueError, "public reservation"),
        ):
            collect.ledger(ceiling, partial=True)

    def test_small_input_verdict(self):
        from precision_results import word

        record = dict(
            info=dict(precision="FP32", device="CPU", backend="torch"),
            bits=30,
            exponent=-148,
            word=1,
            code=1 << 29,
            output_word=1,
        )
        self.assertTrue(word(record, "M4", "cpu")["passed"])
        for field in ("output_word", "code"):
            with self.subTest(field=field):
                self.assertFalse(word({**record, field: 0}, "M4", "cpu")["passed"])

    def test_repeated_input_limits(self):
        from itertools import product

        from input_counts import bounds

        # Exhaust every assignment on a three-pair group of three cases.
        for masks in product(range(8), repeat=3):
            values = bounds(sorted(Counter(masks).items()), 3)
            outcomes = []
            for decisions in product(range(2), repeat=len(masks)):
                hits = sum(v.bit_count() * d for v, d in zip(masks, decisions))
                calls = 3 * sum(decisions)
                positives = sum(v.bit_count() for v in masks)
                outcomes.append((calls, hits, positives - hits + calls - hits))
            self.assertEqual(values["minimum_errors"], min(row[2] for row in outcomes))
            self.assertEqual(
                values["hits_at_zero_false_calls"], max(h for c, h, _ in outcomes if c == h)
            )
            self.assertEqual(
                values["calls_at_full_recall"], min(c for c, h, _ in outcomes if h == positives)
            )

    def test_grouped_uniform_control(self):
        import math
        from itertools import combinations

        from input_counts import uniform

        groups = [dict(members=[0, 1], positive=3, union=2, eligible=5)]
        weights = [0, 2, 0, 1, 0]
        for k in range(6):
            cases = [dict(called=k, pairs=p, hits=0) for p in (2, 1)]
            values = uniform(groups, cases)
            hits = [sum(subset) for subset in combinations(weights, k)]
            self.assertAlmostEqual(values["expected"], math.fsum(hits) / len(hits))
            self.assertAlmostEqual(values["none"], hits.count(0) / len(hits))

    def test_input_census_integrity(self):
        from input_counts import RECORD, derive

        cert = read(ROOT / "certificate.json")["tasks"]["R1"]
        for what in ("duplicate", "member", "pattern"):
            evidence = read(RECORD)
            records = evidence["groups"]["test"]
            if what == "duplicate":
                records[1]["digest"] = records[0]["digest"]
            elif what == "member":
                records[0]["members"].append(records[1]["members"][0])
            else:
                records[0]["patterns"][0][1] += 1
            with self.subTest(key=what), self.assertRaises(ValueError):
                derive(evidence, cert)

    def test_installed_missing_prediction(self):
        from check_example import receipt

        data = read(ROOT / "installed/metal.json")
        data["predictions"].pop(next(iter(data["predictions"])))
        with self.assertRaisesRegex(ValueError, "prediction coverage"):
            receipt("metal", data["predictions"])

    def test_installed_invalid_coordinate(self):
        from check_example import receipt

        data = read(ROOT / "installed/cpu.json")
        rows = data["predictions"]
        for bad in (float("inf"), 1e6):
            with self.subTest(value=bad), self.assertRaises(ValueError):
                next(iter(rows.values()))[0][0] = bad
                receipt("cpu", rows)

    def test_installed_changed_record(self):
        from check_example import installed_records

        for field in ("max_relative_error", "wheel_sha256", "input_sha256", "engine"):

            def altered(path, key=field):
                d = read(path)
                if Path(path) == ROOT / "installed/cpu.json":
                    d[key] = None
                return d

            with (
                self.subTest(field=field),
                patch("check_example.read", side_effect=altered),
                self.assertRaisesRegex(ValueError, "installed cpu"),
            ):
                installed_records()

    def test_immutable_records(self):
        self.assertTrue(verify_design())
        self.assertTrue(verify_range())
        self.assertEqual(history()["passed"], sum(r["passed"] for r in history()["verdicts"]))
        self.assertGreater(obstruction()["infimum"], obstruction()["threshold"])


if __name__ == "__main__":
    unittest.main()
