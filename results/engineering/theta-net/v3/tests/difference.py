# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
def compare(ref, new):
    if set(ref) != set(new):
        raise ValueError("Output keys differ")
    errors = {}
    same = {}
    for key in ref:
        a, b = ref[key], new[key]
        if a.shape != b.shape or not np.isfinite(a).all() or not np.isfinite(b).all():
            raise ValueError(key)
        scale = float(np.max(np.abs(a)))
        diff = float(np.max(np.abs(a.astype(np.float64) - b)))
        same[key] = a.tobytes() == b.tobytes()
        if np.issubdtype(a.dtype, np.integer):
            errors[key] = 0.0 if np.array_equal(a, b) else 1.0
        else:
            errors[key] = diff / scale if scale else (0.0 if diff == 0 else None)
    grads = {k[2:]: v for k, v in errors.items() if k.startswith("g_")}
    outputs = {k: v for k, v in errors.items() if not k.startswith("g_")}
    failed = lambda values: [k for k, v in values.items() if v is None or v >= 1e-5]
    return dict(
        outputs=outputs,
        max_output=max((x for x in outputs.values() if x is not None),default=0.),
        gradients=grads,
        max_gradient=max((x for x in grads.values() if x is not None), default=None),
        failed_gradients=failed(grads),
        failed_outputs=failed(outputs),
        identical=all(same.values()),
        different=[k for k in same if not same[k]],
        pass_strict=not (failed(grads) or failed(outputs)),
    )

