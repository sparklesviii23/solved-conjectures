# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
from duality import example
from xi.observations import host
from xi.training import pack, Step


def test_preparation(ops):
    o = ops
    step = Step(o, 2, -1.0)
    for n in (20, 48, 81):
        e = example(n)
        b = host(e)
        y = e["X"]
        if o.is_torch:
            packet = pack(o.xp, b, y)
            arena = packet.data.to(o.device)
            device, label = packet.unpack(arena)
            assert all(
                v == device[k] if k == "task" else np.array_equal(v, o.numpy(device[k]))
                for k, v in b.items()
            )
        else:
            device = o.convert(b)
            label = o.array(np.pad(y, ((0, len(b["raw"]) - n), (0, 0))))
        assert "target" not in device and "X" not in device
        assert np.array_equal(o.numpy(label)[:n], y)
        if o.device != "cuda":
            current = o.numpy(step.vector.value).copy()
            obj = step.local_step(device, label, 1e-4)
            assert np.isfinite(o.numpy(obj))
            assert not np.array_equal(o.numpy(step.vector.value), current)
            assert not np.array_equal(o.numpy(step.ema), current)
