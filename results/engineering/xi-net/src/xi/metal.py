# (c) 2026 Vlad-Andrei Pomirleanu
"""Build a symmetric slot permutation without a fourth-order comparison array."""

import mlx.core as mx

_incidence = mx.fast.metal_kernel(
    name="xi_intersections",
    input_names=["index", "live"],
    output_names=["rev", "slots"],
    source="""
        uint x=thread_position_in_grid.x;
        uint e=x/K;
        uint i=e/K;
        uint h=x%K;
        uint j=index[e];
        uint t=index[i*K+h];
        uint position=K;
        uint back=K;
        if(live[e]){
            for(uint b=0;b<K;b++){
                uint ptr=j*K+b;
                if(live[ptr]){
                    uint v=index[ptr];
                    if(v==t)position=b;
                    if(v==i)back=b;
                }
            }
        }
        if(h==0)rev[e]=live[e]?j*K+back:e;
        slots[x]=live[i*K+h]?position:K;
    """,
)


def incidence(index, valid):
    n, k = index.shape
    return tuple(
        _incidence(
            inputs=[index, valid],
            template=[("K", k)],
            output_shapes=[(n, k), (n, k, k)],
            output_dtypes=[mx.int32, mx.uint8],
            grid=(n * k * k, 1, 1),
            threadgroup=(256, 1, 1),
        )
    )
