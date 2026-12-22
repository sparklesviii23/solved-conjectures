# (c) 2026 Vlad-Andrei Pomirleanu
"""Two successive integer shears on eight slot vectors per SIMD group."""

from functools import lru_cache
import mlx.core as mx
from .metal_v2 import kernel

_HEADER = """
    using Mat = simdgroup_float8x8;
    const uint id = thread_position_in_grid.x;
    const uint lane=id%32, start=(id/32)*8;
    const uint col=((lane/8)%2)*4+(lane%2)*2;
    const uint row=start+((lane/16)*4+(lane%8)/2);
    const float sq = as_type<float>(uint(127+BITS-eq)<<23);
    const float sp = as_type<float>(uint(127+BITS-ep)<<23);
    const float iq = 1.f/sq, ip=1.f/sp;
    long2 q[4], p[4];
    Mat d[4];
    #pragma unroll
    for(int j=0;j<4;j++) {
        simdgroup_load(d[j],drive+start*32+8*j,32);
    }
"""

_INIT = """
    #pragma unroll
    for(int j=0;j<4;j++){
        uint i=row*64+8*j+col;
        q[j]=long2(int2(float2(z[i],z[i+1])*sq));
        p[j]=long2(int2(float2(z[i+32],z[i+33])*sp));
    }
"""

_LOAD = """
    #pragma unroll
    for(int j=0;j<4;j++){
        uint i=row*64+8*j+col;
        q[j]=long2(last[i],last[i+1]);
        p[j]=long2(last[i+32],last[i+33]);
    }
"""

_SEED = """
    Mat dq[4],dp[4],dd[4];
    #pragma unroll
    for(int j=0;j<4;j++) {
        simdgroup_load(dq[j],seed+start*64+8*j,64);
        simdgroup_load(dp[j],seed+start*64+32+8*j,64);
        dd[j]=make_filled_simdgroup_matrix<float,8,8>(0.f);
    }
"""

_STORE = """
    #pragma unroll
    for(int j=0;j<4;j++){
        uint i=row*64+8*j+col;
        terminal[i]=q[j].x;
        terminal[i+1]=q[j].y;
        terminal[i+32]=p[j].x;
        terminal[i+33]=p[j].y;
        float2 a=float2(q[j])*iq,b=float2(p[j])*ip;
        y[i]=a.x; y[i+1]=a.y; y[i+32]=b.x; y[i+33]=b.y;
    }
"""

_STORE_GRAD = """
    #pragma unroll
    for(int j=0;j<4;j++){
        simdgroup_store(dq[j],dz+start*64+8*j,64);
        simdgroup_store(dp[j],dz+start*64+32+8*j,64);
        simdgroup_store(dd[j],dr+start*32+8*j,32);
    }
"""

_KICK = """
    {
        #pragma unroll
        for(int j=0;j<4;j++){
            Mat force=make_filled_simdgroup_matrix<float,8,8>(0.f), w;
            #pragma unroll
            for(int k=0;k<4;k++){
                simdgroup_load(w,a@+8*k*32+8*j,32);
                simdgroup_multiply_accumulate(force,d[k],w,force);
            }
            float2 v=float2(force.thread_elements()[0],force.thread_elements()[1]);
            int c=8*j+col;
            float2 t=metal::precise::tanh((v+float2(q[j])*(.5f*iq))+float2(b@[c],b@[c+1]));
            p[j] SIGN= long2(int2((.45f*t)*sp));
            FORCE_GRAD
        }
    }
"""

_KICK_GRAD = """
            float2 df=.45f*float2(dp[j].thread_elements()[0],dp[j].thread_elements()[1])*(1.f-t*t);
            force.thread_elements()[0]=df.x;force.thread_elements()[1]=df.y;
            dq[j].thread_elements()[0]+=.5f*df.x; dq[j].thread_elements()[1]+=.5f*df.y;
            simdgroup_store(force,F@+start*32+j*8,32);
            #pragma unroll
            for(int k=0;k<4;k++){
                simdgroup_load(w,a@+8*k*32+8*j,32,ulong2(0),true);
                simdgroup_multiply_accumulate(dd[k],force,w,dd[k]);
            }
"""

_DRIFT = """
    {
        Mat u[4],v[4],w;
        #pragma unroll
        for(int j=0;j<4;j++){
            float2 val=float2(p[j])*ip;
            u[j].thread_elements()[0]=val.x;u[j].thread_elements()[1]=val.y;
            v[j]=make_filled_simdgroup_matrix<float,8,8>(0.f);
            DRIFT_INPUT
        }
        #pragma unroll
        for(int k=0;k<8;k++){
            Mat hidden=make_filled_simdgroup_matrix<float,8,8>(0.f);
            #pragma unroll
            for(int j=0;j<4;j++){
                simdgroup_load(w,w@+j*8*64+k*8,64);
                simdgroup_multiply_accumulate(hidden,u[j],w,hidden);
            }
            int c=8*k+col;
            float2 t=metal::precise::tanh(float2(hidden.thread_elements()[0],
                hidden.thread_elements()[1])+float2(c@[c],c@[c+1]));
            hidden.thread_elements()[0]=t.x; hidden.thread_elements()[1]=t.y;
            #pragma unroll
            for(int j=0;j<4;j++){
                simdgroup_load(w,w@+j*8*64+k*8,64,ulong2(0),true);
                simdgroup_multiply_accumulate(v[j],hidden,w,v[j]);
            }
            DRIFT_GRAD
        }
        #pragma unroll
        for(int j=0;j<4;j++){
            float2 val=float2(v[j].thread_elements()[0],v[j].thread_elements()[1]);
            q[j] SIGN= long2(int2((-gain[@]*val)*sq));
        }
    }
"""

_DRIFT_INPUT = """
            simdgroup_store(u[j],P@+start*32+j*8,32);
            Mat bar=dq[j];
            bar.thread_elements()[0]*=-gain[@];
            bar.thread_elements()[1]*=-gain[@];
            simdgroup_store(bar,Y@+start*32+j*8,32);
"""

_DRIFT_GRAD = """
            simdgroup_store(hidden,H@+start*64+k*8,64);
            Mat grad=make_filled_simdgroup_matrix<float,8,8>(0.f);
            #pragma unroll
            for(int j=0;j<4;j++){
                simdgroup_load(w,w@+j*8*64+k*8,64);
                simdgroup_multiply_accumulate(grad,dq[j],w,grad);
            }
            grad.thread_elements()[0]*=-gain[@]*(1.f-t.x*t.x);
            grad.thread_elements()[1]*=-gain[@]*(1.f-t.y*t.y);
            simdgroup_store(grad,T@+start*64+k*8,64);
            #pragma unroll
            for(int j=0;j<4;j++){
                simdgroup_load(w,w@+j*8*64+k*8,64,ulong2(0),true);
                simdgroup_multiply_accumulate(dp[j],grad,w,dp[j]);
            }
"""


@lru_cache(maxsize=3)
def operation(mode):
    reverse, grad = mode != "advance", mode == "adjoint"
    args = ("last" if reverse else "z") + " drive eq ep a0 b0 w0 c0 a1 b1 w1 c1 gain"
    out = "y terminal"
    code = _HEADER + (_LOAD if reverse else _INIT)
    if grad:
        args += " seed"
        out = "dz dr F0 P0 Y0 H0 T0 F1 P1 Y1 H1 T1"
        code += _SEED
    for i in ((1, 0) if reverse else (0, 1)):
        action = (_DRIFT + _KICK) if reverse else (_KICK + _DRIFT)
        action = action.replace("DRIFT_INPUT", _DRIFT_INPUT if grad else "")
        action = action.replace("DRIFT_GRAD", _DRIFT_GRAD if grad else "")
        action = action.replace("FORCE_GRAD", _KICK_GRAD if grad else "")
        code += action.replace("@",str(i)).replace("SIGN","-" if reverse else "+")
    code += _STORE_GRAD if grad else _STORE
    return kernel("integer_" + mode, args, out, code)


def launch(mode, x, drive, exps, weights, gain, bits, seed=None):
    if x.shape[-1] != 64 or x.size % 512 or len(weights) != 8:
        raise ValueError("Invalid symplectic tile")
    args = [x, drive, *exps, *weights, gain]
    shapes = [x.shape, x.shape]
    types = [mx.float32, mx.int64]
    if seed is not None:
        args.append(seed)
        shapes = [x.shape, drive.shape] + [drive.shape]*3 + [x.shape]*2
        shapes += shapes[2:]
        types = [mx.float32] * len(shapes)
    return operation(mode)(
        inputs=args, template=[("BITS",bits)], output_shapes=shapes, output_dtypes=types,
        grid=(x.size//16, 1, 1), threadgroup=(128,1,1)
    )


def gains(params):
    return mx.stack([1 / mx.maximum(mx.max(mx.sum(mx.abs(w),axis=1)), 16.)
                     for w in params[2::4]])


def shear(o, x, drive, params, cfg, exps):
    from omega.projection import block_product
    gain = gains(params)

    @mx.custom_function
    def step(v, u, *weights):
        return tuple(launch("advance", v, u, exps, weights[:-1], weights[-1], cfg.bits))

    @step.vjp
    def backward(primals, cot, out):
        _, u, *weights, scale = primals
        dz, dd, *partials = launch("adjoint", out[1], u, exps, weights, scale, cfg.bits, cot[0])
        grads, dg = [], []
        for j in range(2):
            f,p,y,h,t = partials[5*j:5*j+5]
            a = block_product(o,u,f)
            explicit = block_product(o,y,h)
            w = explicit + block_product(o,p,t)
            dg.append((explicit * weights[4*j+2]).sum()/scale[j])
            grads.extend((a, f.sum(1).sum(0), w, t.sum(1).sum(0)))
        return (dz,dd,*grads,mx.stack(dg))

    return step(x, drive, *params, gain)[0]

