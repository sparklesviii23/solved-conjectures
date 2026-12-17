"""PlanarTriMul: graph-ordered H^2 / hierarchical low-rank triangle multiplicative contraction."""

__author__ = "Pomirleanu Vlad-Andrei"
from .planar_layout import Graph, Layout, build_layout, spectral_coords, ORDERINGS
from .admissibility import BlockPlan, leaf_plan, tree_partition, TreePartition
from .fast_jl import Sketch, fwht
from .h2_trimul import H2Config, H2Operator, h2_trimul, dense_trimul, rel_fro, rel_spec, flop_model

__all__ = [
    "Graph", "Layout", "build_layout", "spectral_coords", "ORDERINGS",
    "BlockPlan", "leaf_plan", "tree_partition", "TreePartition",
    "Sketch", "fwht",
    "H2Config", "H2Operator", "h2_trimul", "dense_trimul", "rel_fro", "rel_spec", "flop_model",
]
