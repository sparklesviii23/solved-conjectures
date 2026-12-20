# (c) 2026 Vlad-Andrei Pomirleanu
"""Recompute the resource bound and all posted charges, by application."""

from datetime import datetime, timezone
from decimal import Decimal
import json
from pathlib import Path
from protect import base, digest


def require(x):
    if not x:
        raise ValueError("Invalid resource record")


def verify(state, previous, complete=False):
    prior = base / "omega2-net/results/modal_ledger.json"
    previous_usd = Decimal(json.loads(prior.read_text())["total_usd"])
    require(digest(prior) == previous["source_sha256"] == state["source_sha256"])
    require(previous_usd == Decimal(previous["total_usd"]) == Decimal(state["prior_usd"]))
    require(
        state["running_containers"] == 0 and Decimal(state["increment_cap_usd"]) == Decimal("5.00")
    )
    paid = Decimal(0)
    pending = Decimal(0)
    ids = set()
    labels = set()
    last = 0
    for j in state["jobs"]:
        require(
            j["app_id"] not in ids
            and j["phase"] not in labels
            and j["start_ns"] > last
            and j["end_ns"] > j["start_ns"]
        )
        ids.add(j["app_id"])
        labels.add(j["phase"])
        last = j["end_ns"]
        require(j["status"] in ("completed", "completed-with-errors", "interrupted"))
        require(
            j["gpu"] in ("L4", "A100-80GB")
            and j["workers"] == 1
            and j["retries"] == 0
            and j["containers_after"] == 0
        )
        plan = json.loads((Path("results") / j["phase"] / "plan.json").read_text())
        require(
            plan["gpu"] == j["gpu"]
            and plan["timeout"] == j["timeout_s"]
            and plan["name"] == j["phase"]
        )
        rate = Decimal(".00032") if plan["gpu"] == "L4" else Decimal(".00090")
        reservation = (plan["timeout"] + 240) * rate + Decimal(".04")
        require(
            Decimal(j["reserve"]) == reservation and paid + pending + reservation <= Decimal("5.00")
        )
        charges = Decimal(0)
        keys = set()
        cover = 0.0
        for r in j.get("resources", []):
            key = json.dumps(r, sort_keys=True)
            require(key not in keys and r["object_id"] == j["app_id"])
            keys.add(key)
            charges += Decimal(str(r["cost"]))
            start = (
                datetime.fromisoformat(r["interval_start"]).replace(tzinfo=timezone.utc).timestamp()
            )
            cover = max(cover, start + 3600)
        require(0 <= charges <= reservation)
        if j["billed_usd"] is None:
            require(not complete and charges == Decimal(str(j.get("posted_usd", 0))))
            pending += reservation
        else:
            require(
                bool(keys)
                and cover > j["end_ns"] * 1.0e-9
                and charges == Decimal(str(j["billed_usd"]))
            )
            paid += charges
    require(paid + pending <= Decimal("5.00"))
    if pending:
        require(state["total_usd"] is None and state["increment_usd"] is None)
    else:
        require(
            Decimal(state["total_usd"]) == previous_usd + paid
            and Decimal(state["increment_usd"]) == paid
        )
    return dict(
        prior=str(previous_usd),
        paid=str(paid),
        pending=str(pending),
        jobs=len(ids),
        running=state["running_containers"],
    )
