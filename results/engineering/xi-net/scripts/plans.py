# (c) 2026 Vlad-Andrei Pomirleanu
"""One process per seed or order. The clock stops at the last synchronized update."""

import json
from pathlib import Path
from release_gate import AUTHOR, LOCK


def plans():
    orders = [2**k for k in range(8, 17)]
    config = json.loads(Path("protocol/acceptance.json").read_text())

    def profile(device):
        return [
            [
                f"n{n}",
                ["scaling", "metal" if device == "M4" else "cuda", str(n)],
                420 if n >= 32768 else 240,
            ]
            for n in orders
            if n <= config["scaling"]["end"][device]
        ]

    def jobs(device, tasks, scratch=False):
        for task in tasks:
            for method in config["Holdout"]["models"] if scratch else ["Xi-Net"]:
                for s in config["seeds"]:
                    args = ["trial", "metal" if device == "M4" else "cuda", task, str(s)]
                    if scratch:
                        args += ["--method", method, "--scratch"]
                    elif device == "L4" and s == 0 and task in config["ablations"]["tasks"]:
                        args.append("--ablate")
                    yield [
                        f"{task}_{method}_{s}",
                        args,
                        config["budgets"][task] + (450 if device == "M4" else 330),
                    ]

    for tag, hardware, tasks, limit, scratch in [
        ("ad-m4", "M4", ["A", "D"], 5400, False),
        ("ad-l4", "L4", ["A", "D"], 4050, False),
        ("public-l4", "L4", ["R1", "R2"], 1300, False),
        ("scratch-l4", "L4", ["R1"], 2280, True),
        ("grid-m4", "M4", [], 3000, False),
        ("grid-l4", "L4", [], 900, False),
        ("grid-a100", "A100-80GB", [], 1050, False),
    ]:
        commands = list(jobs(hardware, tasks, scratch)) if tasks else profile(hardware)
        yield dict(
            author=AUTHOR,
            name="locked-" + tag,
            gpu=hardware,
            commands=commands,
            timeout=limit,
            tasks=[] if scratch else tasks,
            holdout=scratch,
        )


if __name__ == "__main__":
    if LOCK.exists():
        raise ValueError("Frozen plan")
    for item in plans():
        (Path("protocol") / (item["name"] + ".json")).write_text(json.dumps(item, indent=2) + "\n")
        print(item["name"], len(item["commands"]))
