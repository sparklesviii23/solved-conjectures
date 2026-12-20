# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
from inputs import dataset, signature
from registered import derive
from evaluation import score_one, control, contact_table, group_by_input
from plans import schedule


def test_old_fields():
    for task in ("R1", "Scratch"):
        e = dataset(task)["train"][0]
        v = derive(e["feats"][:, :4])
        assert all(np.array_equal(v[k], e[k]) for k in v)


def test_same_input_table():
    e = dataset("R1")["train"][0]
    q = e["X"].tolist()
    record = dict(source=signature(e, "R1"), coordinates=q)
    counts = group_by_input("R1", [record, record], [e, e])
    assert len(counts) == 1 and counts[0]["entries"] == 2
    assert counts[0]["hits"] == counts[0]["pairs"] == counts[0]["calls"]


def test_uniform_without_replacement():
    c = np.zeros((14, 14), bool)
    c[0, 12] = 1
    v = c.copy()
    v[1, 13] = 1
    item = control(c, v)
    assert item["uniform_hits"] == 2 / 3 and abs(item["uniform_any"] - 2 / 3) < 1.0e-10
    q = contact_table([item, item])
    assert q["hits"] == 2 and q["f1"] == 2 / 3
    z = contact_table([control(c & False, v)])
    assert z["precision"] is None and z["recall"] == 0


def test_improper_rotation():
    for task in ("A", "R1", "R2", "Scratch"):
        e = dataset(task)["train"][0]
        x = -e["X"]
        q = score_one(task, x, e)
        assert q["orthogonal_rmsd"] < 1.0e-6 and q["reflected"]
        assert q["rigid_rmsd"] > 0.1 and q["agreement"] == 1.0
        assert (q["rmsd"] < 1.0e-6) == (task == "A")


def test_schedule():
    assert len(schedule()) == len(set(schedule())) == 50
    assert sum(k.startswith("scale_") for k in schedule()) == 8
