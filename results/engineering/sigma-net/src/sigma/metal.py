# (c) 2026 Vlad-Andrei Pomirleanu
"""Build a symmetric slot permutation without a fourth-order comparison array."""

import mlx.core as mx

_incidence = mx.fast.metal_kernel(
    name="sigma_intersections",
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


_dot = mx.fast.metal_kernel(
    name="sigma_dot",
    input_names=["u", "v", "nbr", "live"],
    output_names=["z"],
    source="""
    uint x=thread_position_in_grid.x;
    uint c=x%C, edge=x/C, i=edge/K, j=nbr[edge];
    float sum=0;
    for(uint a=0;a<P;a++)
        sum=fma(u[(i*C+c)*P+a],v[(j*C+c)*P+a],sum);
    z[x]=live[edge]?sum:0.f;
    """,
)

_times = mx.fast.metal_kernel(
    name="sigma_times",
    input_names=["w", "v", "nbr", "live"],
    output_names=["z"],
    source="""
    uint x=thread_position_in_grid.x;
    uint c=(x/P)%C, a=x%P, i=x/(C*P);
    float sum=0;
    for(uint h=0;h<K;h++){
        uint e=i*K+h;
        if(live[e])sum=fma(w[e*C+c],v[(nbr[e]*C+c)*P+a],sum);
    }
    z[x]=sum;
    """,
)

_common = mx.fast.metal_kernel(
    name="sigma_common",
    input_names=["a", "b", "nbr", "tri"],
    output_names=["z"],
    source="""
    uint x=thread_position_in_grid.x;
    uint c=x%C, edge=x/C, i=edge/K, j=nbr[edge];
    float sum=0;
    for(uint h=0;h<K;h++){
        uint q=tri[edge*K+h];
        if(q<K)sum=fma(a[(i*K+h)*C+c],b[(j*K+q)*C+c],sum);
    }
    z[x]=sum;
    """,
)

_sample = mx.fast.metal_kernel(
    name="sigma_samples",
    input_names=["a", "nbr"],
    output_names=["z"],
    source="""
    uint x=thread_position_in_grid.x;
    uint c=x%16, edge=x/16, i=edge/K, j=nbr[edge];
    float sum=0;
    for(uint h=0;h<64;h++)
        sum=fma(a[i*256+h*4+c/4],a[j*256+h*4+c%4],sum);
    z[x]=sum;
    """,
)


def sample(modes, columns):
    n, k = columns.shape
    return _sample(
        inputs=[modes, columns],
        template=[("K", k)],
        output_shapes=[(n, k, 16)],
        output_dtypes=[mx.float32],
        grid=(n * k * 16, 1, 1),
        threadgroup=(256, 1, 1),
    )[0]


def products(s):
    """Three edge contractions with gather-only, single-writer adjoints."""
    n, k = s.nbr.shape

    def reverse(z):
        return z.reshape(n * k, -1)[s.reverse].reshape(z.shape)

    def apply(kernel, a, b, shape):
        c = b.shape[1] if b.ndim == 3 and kernel is not _common else b.shape[-1]
        params = [("K", k), ("C", c)]
        if kernel is not _common:
            params.append(("P", b.shape[-1]))
        mask = s.tri if kernel is _common else s.valid
        return kernel(
            inputs=[a, b, s.nbr, mask],
            template=params,
            output_shapes=[shape],
            output_dtypes=[mx.float32],
            grid=(shape[0] * shape[1] * shape[2], 1, 1),
            threadgroup=(256, 1, 1),
        )[0]

    def e(u, v):
        return apply(_dot, u, v, (n, k, v.shape[1]))

    def t(w, v):
        return apply(_times, w, v, v.shape)

    def f(a, b):
        return apply(_common, a, b, a.shape)

    edge = mx.custom_function(e)
    times = mx.custom_function(t)
    common = mx.custom_function(f)

    @edge.vjp
    def dot_adjoint(primals, g, result):
        u, v = primals
        return t(g, v), t(reverse(g), u)

    @times.vjp
    def times_adjoint(primals, g, result):
        w, v = primals
        return e(g, v), t(reverse(w), g)

    @common.vjp
    def common_adjoint(primals, g, result):
        a, b = primals
        return f(g, reverse(b)), f(reverse(g), reverse(a))

    return edge, times, common
