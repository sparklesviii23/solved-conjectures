# (c) 2026 Vlad-Andrei Pomirleanu
"""Metal fixed-grid arithmetic. Each output has exactly one writer."""

import mlx.core as a

_header = """
inline long lattice(float x, int e, int bits) {
    int raw = as_type<int>(x);
    int biased = (raw >> 23) & 255;
    int m = (raw & 8388607) | (int(biased > 0) << 23);
    int shift = max(1, biased) - 150 + bits - e;
    int mag = (m << clamp(shift, 0, 29)) >> clamp(-shift, 0, 30);
    return long(raw < 0 ? -mag : mag);
}
"""

_pack = a.fast.metal_kernel(
    name="omega_to_grid",
    input_names=["x", "e"],
    output_names=["y"],
    header=_header,
    source="""
    uint i=thread_position_in_grid.x;
    y[i]=lattice(x[i],e,BITS);
    """,
)

_sum = a.fast.metal_kernel(
    name="omega_star_sum",
    input_names=["x", "e"],
    output_names=["y"],
    header=_header,
    source="""
    uint i=thread_position_in_grid.x;
    uint start=(i/WIDTH)*WIDTH*K + i%WIDTH;
    long total=0;
    for(uint k=0;k<K;k++) total+=lattice(x[start+k*WIDTH],e,BITS);
    y[i]=total;
    """,
)


def encode(x, e, bits):
    if x.ndim == 0:
        return encode(x.reshape(1), e, bits).reshape(())
    return _pack(
        inputs=[a.stop_gradient(x), e],
        template=[("BITS", bits)],
        output_shapes=[x.shape],
        output_dtypes=[a.int64],
        grid=(x.size, 1, 1),
        threadgroup=(256, 1, 1),
    )[0]


def star(x, e, bits):
    n, k = x.shape[:2]
    return _sum(
        inputs=[a.stop_gradient(x), e],
        template=[("WIDTH", x.size // (n * k)), ("K", k), ("BITS", bits)],
        output_shapes=[(n, *x.shape[2:])],
        output_dtypes=[a.int64],
        grid=(x.size // k, 1, 1),
        threadgroup=(256, 1, 1),
    )[0]


_restore = a.fast.metal_kernel(
    name="omega_restore_grid",
    input_names=["state", "e"],
    output_names=["y"],
    source="""
    uint i=thread_position_in_grid.x;
    long s=state[i];
    int exp=int(e)-BITS;
    int raw=as_type<int>(float(s));
    int biased=((raw>>23)&255)+exp;
    int normal=(clamp(biased,1,254)<<23)|(raw&8388607);
    int drop=clamp(-149-exp,0,29);
    int scale=1<<drop;
    long mag=s<0 ? -s : s;
    int rem=int(mag)&(scale-1);
    int top=int((mag>>drop)&8388607L);
    int up=int(2*rem>scale || (2*rem==scale && (top&1)!=0));
    int sub=int(uint(top+up)<<clamp(149+exp,0,23));
    int payload=biased<=0 ? sub : normal;
    if (biased>=255) payload=2139095040;
    if (s==0) payload=0;
    y[i]=as_type<float>(uint(payload)|(uint(raw)&0x80000000u));
    """,
)


def decode(state, e, bits):
    if state.ndim == 0:
        return decode(state.reshape(1), e, bits).reshape(())
    return _restore(
        inputs=[state, e],
        template=[("BITS", bits)],
        output_shapes=[state.shape],
        output_dtypes=[a.float32],
        grid=(state.size, 1, 1),
        threadgroup=(256, 1, 1),
    )[0]
