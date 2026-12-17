"""© 2026 Vlad-Andrei Pomirleanu."""
import json
import torch
from src.nucleo_planar_wrapper import geometry, nussinov, h2_trimul, H2Config


def test_fallback():
    assert nussinov('GAAAC') == [[0, 4]]


def test_geometry():
    record = json.load(open('results/pairs.json'))
    generator = torch.Generator().manual_seed(7)
    a, b = torch.randn(2, 2, 100, 100, generator=generator)
    for order in ('dual_tree','2d_spectral','1d_seq','random'):
        for size in (32,64):
            layout, plan = geometry(record, order, size)
            assert torch.equal(layout.unpermute(layout.permute(a)), a)
            for direction, ref in [('outgoing', a @ b.mT), ('incoming', a.mT @ b)]:
                result = h2_trimul(a,b,layout,plan,H2Config(rank=size),direction)
                assert (result-ref).abs().max() < 1e-4


if __name__ == '__main__':
    test_fallback()
    test_geometry()
