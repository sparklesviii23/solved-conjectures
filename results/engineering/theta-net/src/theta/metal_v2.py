# (c) 2026 Vlad-Andrei Pomirleanu
"""Deterministic FP32 slot actions. Each output location has exactly one writer."""

import mlx.core as mx


def kernel(name, args, outs, body):
    return mx.fast.metal_kernel(
        name="theta2_" + name, input_names=args.split(), output_names=outs.split(), source=body
    )


def launch(op, args, templates, shapes, groups, threads):
    return op(
        inputs=list(args),
        template=list(templates.items()),
        output_shapes=list(shapes),
        output_dtypes=[mx.float32] * len(shapes),
        grid=(groups * threads, 1, 1),
        threadgroup=(threads, 1, 1),
    )


_sample = kernel(
    "sample",
    "a idx offset",
    "out",
    """
    const uint i=threadgroup_position_in_grid.x;
    const uint tid=thread_position_in_threadgroup.x;
    threadgroup float4 x[64], y[K*64];
    const device float4* field=reinterpret_cast<const device float4*>(a);
    if(tid<64) x[tid]=field[(i+offset[0])*64+tid];
    for(uint u=tid; u<K*64; u+=128)
        y[u]=field[idx[i*K+u/64]*64+u%64];
    threadgroup_barrier(mem_flags::mem_threadgroup);
    for(uint ptr=tid;ptr<K*4;ptr+=128){
        const uint col=ptr%4;
        const uint j=ptr/4;
        float4 acc=0;
        for(uint h=0;h<64;h++){
            acc=fma(float4(x[h][col]),y[j*64+h],acc);
        }
        reinterpret_cast<device float4*>(out)[i*K*4+ptr]=acc;
    }
""",
)


def sample(modes, columns, start=0):
    n, k = columns.shape
    return launch(
        _sample, [modes, columns, mx.array([start], mx.int32)], {"K": k}, [(n, k, 16)], n, 128
    )[0]


_dot = kernel(
    "dot",
    "u v nbr live",
    "out",
    """
    const uint i=threadgroup_position_in_grid.x;
    const uint tid=thread_position_in_threadgroup.x;
    threadgroup float4 buf[C*P/4], col[K*C*P/4];
    for(uint h=tid;h<K*C*P/4;h+=64){
        uint e=i*K+h/(C*P/4);
        col[h]=reinterpret_cast<const device float4*>(v)[nbr[e]*(C*P/4)+h%(C*P/4)];
    }
    for(uint h=tid;h<C*P/4;h+=64)
        buf[h]=reinterpret_cast<const device float4*>(u)[i*(C*P/4)+h];
    threadgroup_barrier(mem_flags::mem_threadgroup);
    const threadgroup float* row=reinterpret_cast<const threadgroup float*>(buf);
    for(uint h=tid;h<K*C;h+=64){
        uint e=i*K+h/C, j=h/C, c=h%C;
        const threadgroup float* val=reinterpret_cast<const threadgroup float*>(col);
        float z=0.0f;
        for(uint l=0;l<P;l++) z=fma(row[c*P+l],val[(j*C+c)*P+l],z);
        out[i*K*C+h]=live[e]?z:0.0f;
    }
""",
)


_times = kernel(
    "times",
    "w v nbr live",
    "out",
    """
    const uint i=threadgroup_position_in_grid.x;
    const uint tid=thread_position_in_threadgroup.x;
    threadgroup float4 buf[K*C/4], values[K*C*P/4];
    for(uint h=tid;h<K*C*P/4;h+=64){
        uint e=i*K+h/(C*P/4);
        values[h]=reinterpret_cast<const device float4*>(v)[nbr[e]*(C*P/4)+h%(C*P/4)];
    }
    for(uint h=tid;h<K*C/4;h+=64)
        buf[h]=reinterpret_cast<const device float4*>(w)[i*(K*C/4)+h];
    threadgroup_barrier(mem_flags::mem_threadgroup);
    const threadgroup float* row=reinterpret_cast<const threadgroup float*>(buf);
    const threadgroup float* val=reinterpret_cast<const threadgroup float*>(values);
    for(uint col=tid;col<C*P;col+=64){
        float z=0.0f;
        for(uint h=0;h<K;h++){
            const uint e=i*K+h;
            if(live[e]) z=fma(row[h*C+col/P],val[h*C*P+col],z);
        }
        out[i*C*P+col]=z;
    }
""",
)


_common = kernel(
    "common",
    "a b nbr tri",
    "out",
    """
    const uint i=threadgroup_position_in_grid.x, tid=thread_position_in_threadgroup.x;
    threadgroup float4 row[K*C/4];
    for(uint h=tid;h<K*C/4;h+=32)
        row[h]=reinterpret_cast<const device float4*>(a)[i*(K*C/4)+h];
    threadgroup_barrier(mem_flags::mem_threadgroup);
    for(uint h=tid;h<K*C/4;h+=32){
        uint e=i*K+h/(C/4), c=h%(C/4);
        const uint j=nbr[e];
        float4 sum=0;
        for(uint q=0;q<K;q++){
            const uint l=tri[e*K+q];
            if(l<K) sum=fma(row[q*(C/4)+c],reinterpret_cast<const device float4*>(b)[(j*K+l)*(C/4)+c],sum);
        }
        reinterpret_cast<device float4*>(out)[i*(K*C/4)+h]=sum;
    }
""",
)


def products(s):
    """The adjoint applies the transpose incidence. All stores are gathers or direct writes."""
    n, k = s.nbr.shape

    def reverse(z):
        return z.reshape(n * k, -1)[s.reverse].reshape(z.shape)

    def dot(u, v):
        _, c, p = u.shape
        assert c * p % 4 == 0
        return launch(_dot, [u, v, s.nbr, s.valid], dict(C=c, P=p, K=k), [(n, k, c)], n, 64)[0]

    def times(w, v):
        _, c, p = v.shape
        assert c % 4 == 0
        return launch(_times, [w, v, s.nbr, s.valid], dict(C=c, P=p, K=k), [v.shape], n, 64)[0]

    def common(a, b):
        c = a.shape[-1]
        assert c % 4 == 0
        return launch(_common, [a, b, s.nbr, s.tri], dict(C=c, K=k), [a.shape], n, 32)[0]

    d, t, f = (mx.custom_function(op) for op in (dot, times, common))

    @d.vjp
    def dp(vals, g, out):
        u, v = vals
        return times(g, v), times(reverse(g), u)

    @t.vjp
    def tp(vals, g, out):
        w, v = vals
        return dot(g, v), times(reverse(w), g)

    @f.vjp
    def fp(vals, g, out):
        a, b = vals
        return common(g, reverse(b)), common(reverse(g), reverse(a))

    return d, t, f


# A row and one head share a resident array. The adjoint first resolves
# the value derivative, then reuses that array for derivatives of the logits.
_PROB = """
    const uint unit=threadgroup_position_in_grid.x, row=unit/4, head=unit%4;
    const uint tid=thread_position_in_threadgroup.x;
    const uint m=valid_shape[1];
    const uint base=row*m;
    const device float4* data=reinterpret_cast<const device float4*>(qkv);
    threadgroup float weights[CAP*CAP];
    threadgroup float4 buf[CAP<=36 ? 432 : 1];
    if(CAP<=36){
        for(uint idx=tid;idx<m*12;idx+=128){
            uint j=idx/12, g=idx%12;
            buf[idx]=data[(base+j)*48+(g/4)*16+head*4+(g%4)];
        }
        threadgroup_barrier(mem_flags::mem_threadgroup);
    }
    for(uint idx=tid;idx<m*m;idx+=128){
        const uint i=idx/m, j=idx%m;
        float q=0;
        #pragma unroll
        for(uint h=0;h<4;h++){
            float4 a=CAP<=36?buf[i*12+h]:data[(base+i)*48+head*4+h];
            float4 b=CAP<=36?buf[j*12+4+h]:data[(base+j)*48+16+head*4+h];
            q+=dot(a,b);
        }
        weights[idx]=valid[base+j]?q*0.25f:-1e8f;
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    const uint lane=tid%4;
    for(uint start=0;start<m;start+=32){
        uint i=start+tid/4;
        float hi=-1.e9f;
        if(i<m) for(uint j=lane;j<m;j+=4) hi=max(hi,weights[i*m+j]);
        hi=max(hi,simd_shuffle_xor(hi,1));
        hi=max(hi,simd_shuffle_xor(hi,2));
        float sum=0;
        if(i<m) for(uint j=lane;j<m;j+=4){
            float v=valid[base+j]?metal::precise::exp(weights[i*m+j]-hi):0.0f;
            weights[i*m+j]=v;
            sum+=v;
        }
        sum+=simd_shuffle_xor(sum,1);
        sum+=simd_shuffle_xor(sum,2);
        if(i<m){
            const float norm=valid[base+i]?1.0f/max(sum,1.e-30f):0.0f;
            for(uint j=lane;j<m;j+=4) weights[i*m+j]*=norm;
        }
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
"""
_att = kernel(
    "attention",
    "qkv valid",
    "out",
    _PROB
    + """
    for(uint idx=tid;idx<m*4;idx+=128){
        const uint i=idx/4, c=idx%4;
        float4 val=0;
        for(uint j=0;j<m;j++){
            float4 v=CAP<=36 ? buf[j*12+8+c]:data[(base+j)*48+32+head*4+c];
            val=fma(float4(weights[i*m+j]),v,val);
        }
        reinterpret_cast<device float4*>(out)[(base+i)*16+head*4+c]=val;
    }
""",
)
_datt = kernel(
    "attention_grad",
    "qkv valid seed value",
    "grad",
    _PROB
    + """
    const device float4* bar=reinterpret_cast<const device float4*>(seed);
    const device float4* y=reinterpret_cast<const device float4*>(value);
    device float4* g=reinterpret_cast<device float4*>(grad);
    threadgroup float rowdot[CAP];
    for(uint ix=tid;ix<m*4;ix+=128){
        const uint j=ix/4,c=ix%4;
        float4 dv=0;
        for(uint i=0;i<m;i++) dv=fma(float4(weights[i*m+j]),bar[(base+i)*16+head*4+c],dv);
        g[(base+j)*48+32+head*4+c]=dv;
    }
    if(tid<m){
        float v=0;
        for(uint c=0;c<4;c++){
            const uint ptr=(base+tid)*16+head*4+c;
            v+=dot(bar[ptr],y[ptr]);
        }
        rowdot[tid]=v;
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    for(uint ptr=tid;ptr<m*m;ptr+=128){
        uint i=ptr/m, j=ptr%m;
        float v=0;
        for(uint c=0;c<4;c++){
            float4 t=CAP<=36 ? buf[j*12+8+c]:data[(base+j)*48+32+head*4+c];
            v+=dot(bar[(base+i)*16+head*4+c],t);
        }
        weights[ptr]*=0.25f*(v-rowdot[i]);
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    for(uint ix=tid;ix<m*4;ix+=128){
        uint i=ix/4, c=ix%4;
        float4 dq=0,dk=0;
        for(uint j=0;j<m;j++){
            float4 q=CAP<=36 ? buf[j*12+c]:data[(base+j)*48+head*4+c];
            float4 k=CAP<=36 ? buf[j*12+4+c]:data[(base+j)*48+16+head*4+c];
            dq=fma(float4(weights[i*m+j]),k,dq);
            dk=fma(float4(weights[j*m+i]),q,dk);
        }
        g[(base+i)*48+head*4+c]=dq;
        g[(base+i)*48+16+head*4+c]=dk;
    }
""",
)


def attention(h, valid):
    n, m, d = h.shape
    if not (1 <= m <= 80 and d == 192 and valid.shape == (n, m)):
        raise ValueError("Attention dimensions")
    arg = dict(CAP=36 if m <= 36 else 80)

    @mx.custom_function
    def attend(x):
        return launch(_att, [x, valid], arg, [(n, m, 64)], 4 * n, 128)[0]

    @attend.vjp
    def adjoint(primals, seed, y):
        if primals.shape!=h.shape or seed.shape!=(n,m,64):
            raise ValueError("Attention adjoint extent")
        return launch(_datt, [primals, valid, seed, y], arg, [h.shape], 4 * n, 128)[0]

    return attend(h)


_NORM = """
    const uint row=threadgroup_position_in_grid.x, tid=thread_position_in_threadgroup.x;
    const uint m=valid_shape[1];
    const device float4* xv=reinterpret_cast<const device float4*>(x);
    threadgroup float4 film[16];
    if(tid<16) film[tid]=reinterpret_cast<const device float4*>(bank)[row*16+tid];
    threadgroup_barrier(mem_flags::mem_threadgroup);
    device float4* dest=reinterpret_cast<device float4*>(out);
"""

_norm = kernel(
    "norm_modulation",
    "x bank valid",
    "out",
    _NORM
    + """
    for(uint j=tid;j<m;j+=64){
        uint pos=row*m+j;
        float sum=0;
        for(uint t=0;t<16;t++){
            float4 r=xv[pos*16+t];
            sum+=dot(r,r);
        }
        float rho=rsqrt(sum/64.0f+1.e-5f);
        for(uint t=0;t<16;t++){
            float4 z=rho*xv[pos*16+t];
            dest[pos*16+t]=valid[pos]?z+0.38f*film[t]+0.12f*film[t]*z:float4(0);
        }
    }
""",
)
_dnorm = kernel(
    "norm_modulation_grad",
    "x bank valid seed",
    "out db",
    _NORM
    + """
    const device float4* dy=reinterpret_cast<const device float4*>(seed);
    threadgroup float4 local[16*CAP];
    for(uint j=tid;j<m;j+=64){
        uint pos=row*m+j;
        float sum=0,inner=0;
        for(uint t=0;t<16;t++){
            uint ptr=pos*16+t;
            float4 r=xv[ptr];
            sum+=dot(r,r);
            inner+=dot(r,dy[ptr]*(1.0f+0.12f*film[t]));
        }
        const float rho=rsqrt(sum/64.0f+1.e-5f);
        for(uint t=0;t<16;t++){
            uint ptr=pos*16+t;
            float4 z=rho*xv[ptr], g=valid[pos]?dy[ptr]:float4(0);
            local[j*16+t]=g*(0.38f+0.12f*z);
            dest[ptr]=valid[pos]?rho*(g*(1.0f+0.12f*film[t])-z*(inner*rho/64.0f)):float4(0);
        }
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    if(tid<16){
        float4 v=0;
        for(uint j=0;j<m;j++) v+=local[j*16+tid];
        reinterpret_cast<device float4*>(db)[row*16+tid]=v;
    }
""",
)


def normalize(h, bank, valid):
    n, m, d = h.shape
    if d != 64 or m > 80 or bank.shape != (n, 64):
        raise ValueError("Modulation dimensions")

    @mx.custom_function
    def norm(x, z):
        return launch(_norm, [x, z, valid], {}, [x.shape], n, 64)[0]

    @norm.vjp
    def adjoint(primals, g, y):
        return tuple(
            launch(
                _dnorm,
                [*primals, valid, g],
                dict(CAP=36 if m <= 36 else 80),
                [h.shape, bank.shape],
                n,
                64,
            )
        )

    return norm(h, bank)

_row_mean = kernel(
    "row_average",
    "x valid",
    "out",
    """
    const uint id = thread_position_in_grid.x;
    uint row=id/64;
    int e=1, count=0;
    for(uint i=0;i<M;i++) {
        if(valid[row*M+i]){
            uint u=as_type<uint>(x[row*M*64+i*64+id%64]);
            e=max(e,int((u>>23)&255)-126);
            count++;
        }
    }
    long total=0;
    for(uint i=0;i<M;i++){
        if(valid[row*M+i]) {
            int raw=as_type<int>(x[row*M*64+i*64+id%64]);
            int b=(raw>>23)&255;
            int word=(raw&8388607)|(int(b>0)<<23);
            int shift=max(1,b)-120-e;
            int v=(word<<clamp(shift,0,29))>>clamp(-shift,0,30);
            total+=long(raw<0?-v:v);
        }
    }
    count=max(1,count);
    long mag=total<0?-total:total;
    long q=mag/long(count);
    int rest=2*int(mag-q*long(count));
    q+=long(rest>count || (rest==count && (q&1L)));
    out[id]=ldexp(float(total<0?-q:q),e-30);
    """,
)


def average(x, valid):
    n, m, d = x.shape
    if d != 64:
        raise ValueError("Invalid channel count")
    return launch(_row_mean, [x, valid], dict(M=m), [(n, 64)], n, 64)[0]


# Four SIMD groups own the four heads of a folded row. No weight crosses
# the threadgroup boundary. The leading 32 columns store triangle channels.
_TILE = """
    using Mat = simdgroup_float8x8;
    const uint id=thread_position_in_grid.x, row=id/128, head=id/32%4;
    const uint lane=id%32, c=(lane/8%2)*4+(lane%2)*2;
    const uint r=(lane/16)*4+(lane%8)/2;
    const uint j=row*16+(id%128)/8, col=id%8;
    float4 t=metal::precise::tanh(reinterpret_cast<const device float4*>(qkv)[j*56+col]);
    const uint base=row*16*224+32+16*head;
    Mat q[4],kt[4],v[4],a[4];
    #pragma unroll
    for(int u=0;u<4;u++){
        int y=(u/2)*8,x=(u%2)*8;
        simdgroup_load(q[u],qkv+base+y*224+x,224);
        simdgroup_load(kt[u],qkv+base+x*224+64+y,224,ulong2(0),true);
        simdgroup_load(v[u],qkv+base+y*224+128+x,224);
    }
    #pragma unroll
    for(int i=0;i<2;i++){
        float hi=-1.e9f;
        #pragma unroll
        for(int k=0;k<2;k++){
            int u=i*2+k;
            simdgroup_multiply(a[u],q[i*2],kt[k]);
            simdgroup_multiply_accumulate(a[u],q[i*2+1],kt[k+2],a[u]);
            #pragma unroll
            for(int z=0;z<2;z++){
                float h=valid[row*16+8*k+c+z]?a[u].thread_elements()[z]*.25f:-1.e8f;
                a[u].thread_elements()[z]=h;
                hi=max(hi,h);
            }
        }
        hi=max(hi,simd_shuffle_xor(hi,1));
        hi=max(hi,simd_shuffle_xor(hi,8));
        float sum=0.f;
        #pragma unroll
        for(int k=0;k<2;k++) for(int z=0;z<2;z++){
            float e=metal::precise::exp(a[2*i+k].thread_elements()[z]-hi);
            a[2*i+k].thread_elements()[z]=e;
            sum+=e;
        }
        sum+=simd_shuffle_xor(sum,1);
        sum+=simd_shuffle_xor(sum,8);
        float norm=valid[row*16+i*8+r]?1.f/sum:0.f;
        #pragma unroll
        for(int k=0;k<2;k++) for(int z=0;z<2;z++)
            a[2*i+k].thread_elements()[z]*=norm;
    }
"""

_att16 = kernel(
    "row16",
    "qkv valid",
    "value ab",
    _TILE + """
    reinterpret_cast<device float2*>(ab)[j*8+col]=.5f*(t.xz+t.yw);
    #pragma unroll
    for(int u=0;u<4;u++){
        int i=u/2,k=u%2;
        Mat out;
        simdgroup_multiply(out,a[i*2],v[k]);
        simdgroup_multiply_accumulate(out,a[i*2+1],v[k+2],out);
        simdgroup_store(out,value+(row*16+8*i)*64+head*16+8*k,64);
    }
""")

_datt16 = kernel(
    "row16_grad",
    "qkv valid seed value dab",
    "grad",
    _TILE + """
    float2 g=reinterpret_cast<const device float2*>(dab)[j*8+col];
    reinterpret_cast<device float4*>(grad)[j*56+col]=(.5f*g.xxyy)*(1.f-t*t);
    threadgroup float matrix[4*256];
    threadgroup float *buf=matrix+256*head;
    Mat dy[4],vt[4];
    #pragma unroll
    for(int u=0;u<4;u++){
        int i=u/2,k=u%2;
        simdgroup_store(a[u],buf+128*i+8*k,16);
        simdgroup_load(dy[u],seed+(row*16+8*i)*64+head*16+8*k,64);
        simdgroup_load(vt[u],qkv+base+128+k*8*224+8*i,224,ulong2(0),true);
    }
    simdgroup_barrier(mem_flags::mem_threadgroup);
    #pragma unroll
    for(int i=0;i<2;i++){
        Mat at[2];
        simdgroup_load(at[0],buf+i*8,16,ulong2(0),true);
        simdgroup_load(at[1],buf+128+i*8,16,ulong2(0),true);
        #pragma unroll
        for(int k=0;k<2;k++){
            Mat dv;
            simdgroup_multiply(dv,at[0],dy[k]);
            simdgroup_multiply_accumulate(dv,at[1],dy[k+2],dv);
            simdgroup_store(dv,grad+base+128+i*8*224+k*8,224);
        }
    }
    simdgroup_barrier(mem_flags::mem_threadgroup);
    #pragma unroll
    for(int i=0;i<2;i++){
        float inner=0.f;
        #pragma unroll
        for(int k=0;k<2;k++){
            uint y=(row*16+i*8+r)*64+head*16+k*8+c;
            inner+=dy[i*2+k].thread_elements()[0]*value[y];
            inner+=dy[i*2+k].thread_elements()[1]*value[y+1];
        }
        inner+=simd_shuffle_xor(inner,1);
        inner+=simd_shuffle_xor(inner,8);
        #pragma unroll
        for(int k=0;k<2;k++){
            Mat da;
            simdgroup_multiply(da,dy[i*2],vt[k]);
            simdgroup_multiply_accumulate(da,dy[i*2+1],vt[k+2],da);
            for(int z=0;z<2;z++)
                a[i*2+k].thread_elements()[z]*=.25f*(da.thread_elements()[z]-inner);
            simdgroup_store(a[i*2+k],buf+128*i+8*k,16);
        }
    }
    simdgroup_barrier(mem_flags::mem_threadgroup);
    #pragma unroll
    for(int i=0;i<2;i++){
        Mat at[2];
        simdgroup_load(at[0],buf+i*8,16,ulong2(0),true);
        simdgroup_load(at[1],buf+128+i*8,16,ulong2(0),true);
        #pragma unroll
        for(int k=0;k<2;k++){
            Mat dk,dq,b0,b1;
            simdgroup_multiply(dk,at[0],q[k]);
            simdgroup_multiply_accumulate(dk,at[1],q[k+2],dk);
            simdgroup_load(b0,qkv+base+64+8*k,224);
            simdgroup_load(b1,qkv+base+64+8*224+8*k,224);
            simdgroup_multiply(dq,a[2*i],b0);
            simdgroup_multiply_accumulate(dq,a[2*i+1],b1,dq);
            simdgroup_store(dk,grad+base+64+i*8*224+k*8,224);
            simdgroup_store(dq,grad+base+i*8*224+k*8,224);
        }
    }
""")

def attention16(z, valid):
    n = len(z)
    if z.shape != (n,16,224):
        raise ValueError("Invalid attention tile")
    @mx.custom_function
    def apply(x):
        return tuple(launch(_att16,[x,valid],{},[(n,16,64),(n,16,16)],n,128))
    @apply.vjp
    def backward(x, g, out):
        return launch(_datt16,[x,valid,g[0],out[0],g[1]],{},[x.shape],n,128)[0]
    return apply(z)


_permutation = kernel(
    "endpoint_permutation",
    "x rev",
    "out",
    """
    const uint ptr=thread_position_in_grid.x;
    const uint row=ptr/(M*D), col=(ptr/D)%M, unit=ptr%D;
    uint source;
    if(col<A) {
        source=(row*M+col)*D + (SWAP ? (unit ^ (D/2)) : unit);
    } else {
        const uint partner=rev[row*(M-A)+col-A];
        source=((partner/(M-A))*M+A+partner%(M-A))*D+unit;
    }
    reinterpret_cast<device float4*>(out)[ptr] =
        reinterpret_cast<const device float4*>(x)[source];
    """
)


def permutation(h,s,oriented):
    """Apply the exact slot permutation and its own transpose. Values move in float4 units."""
    n,m,c=h.shape
    if c not in (8,64) or s.reverse.shape!=(n*(m-s.layout.a),):
        raise ValueError("Invalid edge permutation")
    def flip(x):
        return _permutation(
            inputs=[x,s.reverse], template=[("M",m),("D",c//4),("A",s.layout.a),("SWAP",oriented)],
            output_shapes=[x.shape],output_dtypes=[mx.float32],
            grid=(x.size//4,1,1),threadgroup=(256,1,1)
        )[0]
    op=mx.custom_function(flip)
    @op.vjp
    def backward(primals,g,result):
        return (flip(g),)
    return op(h)


_exponents = kernel(
    "maximum_exponents",
    "x",
    "out",
    """
    const uint tid=thread_position_in_grid.x;
    const uint lane=thread_index_in_simdgroup;
    const uint slot=tid/8, h=tid%8;
    const device uint4* src=reinterpret_cast<const device uint4*>(x);
    uint2 val=0;
    for(uint i=slot;i<x_shape[0]*x_shape[1];i+=threadgroups_per_grid.x*32) {
        const uint4 a=src[i*16+h] & uint4(0x7fffffffu);
        const uint4 b=src[i*16+h+8] & uint4(0x7fffffffu);
        val=max(val,uint2(max(max(a.x,a.y),max(a.z,a.w)),max(max(b.x,b.y),max(b.z,b.w))));
    }
    uint first=simd_max(val.x);
    uint second=simd_max(val.y);
    if(!lane) {
        out[2*(tid/32)]=clamp(int(first>>23)-126,1,128);
        out[2*(tid/32)+1]=clamp(int(second>>23)-126,1,128);
    }
    """
)


def exponents(h):
    """Return max(1,min(128,biased-126)) in each 32-channel field."""
    groups = min((h.size//64+31)//32,4096)
    partial = _exponents(
        inputs=[mx.stop_gradient(h)],output_shapes=[(groups*8,2)],output_dtypes=[mx.int32],
        grid=(groups*256,1,1),threadgroup=(256,1,1)
    )[0]
    e = partial.max(0)
    return e[0], e[1]

_canonical_flip = kernel(
    "pair_flip",
    "x rev",
    "out",
    """
    const uint i=thread_position_in_grid.x;
    const uint row=i/128, slot=(i/16)%8+8*((i/8)%2), unit=i%8;
    uint index=i^4u;
    if(slot>=A){
        const uint partner=rev[row*(16-A)+slot-A];
        uint col=A+partner%(16-A), target=partner/(16-A);
        index=target*128+16*(col%8)+8*(col/8)+unit;
    }
    reinterpret_cast<device float4*>(out)[i]=reinterpret_cast<const device float4*>(x)[index];
    """
)


def canonical_flip(h,s):
    def flip(x):
        return _canonical_flip(
            inputs=[x,s.reverse],template=[("A",s.layout.a)],
            output_shapes=[x.shape],output_dtypes=[mx.float32],
            grid=(x.size//4,1,1),threadgroup=(128,1,1)
        )[0]
    op=mx.custom_function(flip)
    @op.vjp
    def backward(primals,g,result):
        return (flip(g),)
    return op(h)


_CANONICAL = """
    using Mat = simdgroup_float8x8;
    const uint id=thread_position_in_grid.x, row=id/128, head=id/32%4;
    const uint lane=id%32, c=(lane/8%2)*4+(lane%2)*2;
    const uint r=(lane/16)*4+(lane%8)/2;
    const uint m=row*16+8*(head/2);
    const uint pos=row*8*224+32+16*head;
    Mat q[2],kt[2],v[2],a;
    #pragma unroll
    for(int u=0;u<2;u++){
        simdgroup_load(q[u],qkv+pos+8*u,224);
        simdgroup_load(kt[u],qkv+pos+64+8*u,224,ulong2(0),true);
        simdgroup_load(v[u],qkv+pos+128+8*u,224);
    }
    simdgroup_multiply(a,q[0],kt[0]);
    simdgroup_multiply_accumulate(a,q[1],kt[1],a);
    float hi=-1.e9f;
    #pragma unroll
    for(int z=0;z<2;z++){
        float h=valid[m+c+z]?a.thread_elements()[z]*.25f:-1.e8f;
        a.thread_elements()[z]=h;
        hi=max(hi,h);
    }
    hi=max(hi,simd_shuffle_xor(hi,1));
    hi=max(hi,simd_shuffle_xor(hi,8));
    float sum=0.f;
    #pragma unroll
    for(int z=0;z<2;z++){
        float e=metal::precise::exp(a.thread_elements()[z]-hi);
        a.thread_elements()[z]=e;
        sum+=e;
    }
    sum+=simd_shuffle_xor(sum,1);
    sum+=simd_shuffle_xor(sum,8);
    float norm=valid[m+r]?1.f/sum:0.f;
    a.thread_elements()[0]*=norm;
    a.thread_elements()[1]*=norm;
    const uint base=row*8*64+head*16;
    const uint u4=id%8;
    const uint j=row*8+(id%128)/16, halfslot=(id/8)%2;
    const uint band=row*16+(j%8)+8*halfslot;
    const uint addr=j*56+4*halfslot+(u4%4);
    float4 t=metal::precise::tanh(reinterpret_cast<const device float4*>(qkv)[addr]);
"""

_pair_att = kernel(
    "pair_attention",
    "qkv valid",
    "value ab",
    _CANONICAL+"""
    if(u4<4)
        reinterpret_cast<device float4*>(ab)[band*4+u4]=t;
    #pragma unroll
    for(int i=0;i<2;i++){
        Mat out;
        simdgroup_multiply(out,a,v[i]);
        simdgroup_store(out,value+base+8*i,64);
    }
    """
)

_pair_back = kernel(
    "pair_attention_vjp",
    "qkv valid seed value dab",
    "grad",
    _CANONICAL+"""
    if(u4<4) {
        float4 g=reinterpret_cast<const device float4*>(dab)[band*4+u4];
        reinterpret_cast<device float4*>(grad)[addr]=g*(1.f-t*t);
    }
    threadgroup float matrix[4*64];
    threadgroup float *buf=matrix+64*head;
    simdgroup_store(a,buf,8);
    Mat dy[2],vt[2],at;
    float inner=0.f;
    #pragma unroll
    for(int i=0;i<2;i++){
        simdgroup_load(dy[i],seed+base+8*i,64);
        simdgroup_load(vt[i],qkv+pos+128+i*8,224,ulong2(0),true);
        uint y=base+r*64+i*8+c;
        inner+=dy[i].thread_elements()[0]*value[y];
        inner+=dy[i].thread_elements()[1]*value[y+1];
    }
    inner+=simd_shuffle_xor(inner,1);
    inner+=simd_shuffle_xor(inner,8);
    simdgroup_barrier(mem_flags::mem_threadgroup);
    simdgroup_load(at,buf,8,ulong2(0),true);
    #pragma unroll
    for(int i=0;i<2;i++){
        Mat dv;
        simdgroup_multiply(dv,at,dy[i]);
        simdgroup_store(dv,grad+pos+128+8*i,224);
    }
    Mat da;
    simdgroup_multiply(da,dy[0],vt[0]);
    simdgroup_multiply_accumulate(da,dy[1],vt[1],da);
    for(int z=0;z<2;z++)
        a.thread_elements()[z]*=.25f*(da.thread_elements()[z]-inner);
    simdgroup_barrier(mem_flags::mem_threadgroup);
    simdgroup_store(a,buf,8);
    simdgroup_barrier(mem_flags::mem_threadgroup);
    simdgroup_load(at,buf,8,ulong2(0),true);
    #pragma unroll
    for(int i=0;i<2;i++){
        Mat dk,dq,k;
        simdgroup_multiply(dk,at,q[i]);
        simdgroup_load(k,qkv+pos+64+8*i,224);
        simdgroup_multiply(dq,a,k);
        simdgroup_store(dk,grad+pos+64+8*i,224);
        simdgroup_store(dq,grad+pos+8*i,224);
    }
    """
)


def canonical_attention(z,valid):
    """Use two heads for the position slots and two heads for the momentum slots."""
    n=len(z)
    if z.shape!=(n,8,224) or valid.shape!=(n,16):
        raise ValueError("Invalid pair attention shape")
    @mx.custom_function
    def apply(x):
        return tuple(launch(_pair_att,[x,valid],{},[(n,8,64),(n,16,16)],n,128))
    @apply.vjp
    def backward(x,g,out):
        return launch(_pair_back,[x,valid,g[0],out[0],g[1]],{},[x.shape],n,128)[0]
    return apply(z)

_FIELD_INDEX = """
    const uint id=thread_position_in_grid.x;
    const uint row=id/256, slot=(id/16)%16, plane=(id%16)/4;
    const uint ch=row*8+4*(plane/2)+(id%4);
    const bool reverse=plane%2;
    const uint a=ch*P+slot;
    const uint b=ch*L+(slot-P);
    const uint e=(row*(16-P-L)+(slot-P-L))*8+ch%8;
"""

_split_fields = kernel(
    "split_fields", "z", "x v y w data",
    _FIELD_INDEX+"""
    if(slot<P){
        if(reverse) v[a]=z[id];
        else x[a]=z[id];
    } else if(slot<P+L) {
        if(reverse) w[b]=z[id];
        else y[b]=z[id];
    } else if(!reverse) data[e]=z[id];
    """
)
_collect_fields = kernel(
    "collect_fields","x v y w data","z",
    _FIELD_INDEX+"""
    float val=0;
    if(slot<P) val=reverse?v[a]:x[a];
    else if(slot<P+L) val=reverse?w[b]:y[b];
    else if(!reverse) val=data[e];
    z[id]=val;
    """
)


def cross_fields(h,s):
    n,m,c=h.shape
    p,l=s.layout.p,s.layout.local
    if m!=16 or c!=16 or l==0:
        raise ValueError("Invalid cross shape")
    shapes = [(n,8,p)]*2+[(n,8,l)]*2+[(n,16-p-l,8)]
    def launch_field(op,inputs,out):
        return op(inputs=inputs,template=[("P",p),("L",l)],
                  output_shapes=out,output_dtypes=[mx.float32]*len(out),
                  grid=(h.size,1,1),threadgroup=(256,1,1))
    @mx.custom_function
    def apply(z):
        return tuple(launch_field(_split_fields,[z],shapes))
    @apply.vjp
    def backward(z,g,_):
        return launch_field(_collect_fields,list(g),[z.shape])[0]
    return apply(h)


_pull_pivots = kernel(
    "pull_pivot",
    "g idx e",
    "out",
    """
    const uint id = thread_position_in_grid.x;
    const uint row=id/W, base=(LOCAL?row/64:0)*P;
    long q=0;
    for(uint k=0;k<P;k++)
        if(idx[base+k]==row) q+=g[(base+k)*W+id%W];
    long s=q;
    int exp=int(e)-30;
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
    out[id]=as_type<float>(uint(payload)|(uint(raw)&0x80000000u));
    
    """
)


def pivot_rows(o,x,idx,local):
    """One reciprocal lookup per output item. Each leaf owns all its pivot indices."""
    from omega.dyadic import exponent,encode
    ids=idx.reshape(-1)
    p=idx.shape[-1]
    @mx.custom_function
    def apply(u):
        return u[ids]
    @apply.vjp
    def backward(u,g,_):
        e=exponent(o,g)
        q=encode(o,g,e,30)
        v=_pull_pivots(
            inputs=[q,ids,e],template=[("W",u.size//len(u)),("LOCAL",local),("P",p)],
            output_shapes=[u.shape],output_dtypes=[mx.float32],
            grid=(u.size,1,1),threadgroup=(256,1,1)
        )[0]
        return v
    return apply(x)

