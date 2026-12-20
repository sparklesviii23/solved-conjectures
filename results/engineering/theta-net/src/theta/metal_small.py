# (c) 2026 Vlad-Andrei Pomirleanu
"""FP32 factorizations for bounded pivot blocks and three-column frames."""

import mlx.core as mx
from .metal_v2 import kernel,launch


_cholesky = kernel(
    "ridge_inverse","a ridge","x gram",
    """
    const uint id=thread_position_in_grid.x;
    const uint start=id*P*P;
    float l[P][P];
    float sum=0;
    for(int i=0;i<P*P;++i) sum+=a[start+i]*a[start+i];
    float eps=ridge*(sum/P+.0001f);
    for(int i=0;i<P;i++) {
        for(int j=0;j<=i;j++) {
            float dot=i==j?eps:0.f;
            for(int k=0;k<P;k++) dot+=a[start+k*P+i]*a[start+k*P+j];
            for(int k=0;k<j;k++) dot-=l[i][k]*l[j][k];
            l[i][j]=(i==j)?sqrt(dot):dot/l[j][j];
        }
    }
    for(int k=0;k<P;k++){
        float2 col[P];
        for(int i=0;i<P;i++){
            float2 b=float2(a[start+k*P+i],i==k?1.f:0.f);
            for(int j=0;j<i;j++) b-=col[j]*l[i][j];
            col[i]=b/l[i][i];
        }
        for(int i=P-1;i>=0;i--){
            float2 b=col[i];
            for(int j=i+1;j<P;j++) b-=col[j]*l[j][i];
            col[i]=b/l[i][i];
            x[start+i*P+k]=col[i].x;
            gram[start+i*P+k]=col[i].y;
        }
    }
    """,
)


def ridge_inverse(a,ridge):
    """The normal equations are bounded by 1+P/ridge in spectral condition."""
    p = a.shape[-1]
    if p not in (4,6,8) or ridge<.125:
        raise ValueError("Invalid damped block")
    @mx.custom_function
    def solve(x):
        return tuple(launch(_cholesky,[x,mx.array(ridge)],dict(P=p),
                            [a.shape,a.shape],a.size//(p*p),1))
    @solve.vjp
    def backward(m,g,out):
        x,q = out
        z = q @ g[0]
        u = (mx.eye(p)-m@x) @ z.swapaxes(-1,-2) - (m@z) @ x.swapaxes(-1,-2)
        return u - (2.*ridge/p) * (z*x).sum(axis=(-1,-2),keepdims=True)*m
    return solve(a)[0]


_qr = kernel(
    "thin_qr","x","q inv",
    """
    uint tid=thread_position_in_grid.x;
    uint n=x_shape[0];
    threadgroup float3 a[512];
    float total=0.f;
    for(uint i=tid;i<n;i+=32) {
        float3 v=float3(x[3*i],x[3*i+1],x[3*i+2]);
        a[i]=v;
        total+=v.x*v.x;
    }
    float d0=rsqrt(simd_sum(total)+1.e-20f);
    float2 s=0.f;
    for(uint i=tid;i<n;i+=32) {
        a[i].x*=d0;
        s+=a[i].x*a[i].yz;
    }
    s=simd_sum(s);
    total=0.f;
    for(uint i=tid;i<n;i+=32) {
        a[i].yz-=s*a[i].x;
        total+=a[i].y*a[i].y;
    }
    float d1=rsqrt(simd_sum(total)+1.e-20f);
    float t=0.f;
    for(uint i=tid;i<n;i+=32) {
        a[i].y*=d1;
        t+=a[i].y*a[i].z;
    }
    t=simd_sum(t);
    total=0.f;
    for(uint i=tid;i<n;i+=32) {
        a[i].z-=a[i].y*t;
        total+=a[i].z*a[i].z;
    }
    float d2=rsqrt(simd_sum(total)+1.e-20f);
    for(uint i=tid;i<n;i+=32){
        q[3*i]=a[i].x; q[3*i+1]=a[i].y; q[3*i+2]=a[i].z*d2;
    }
    if(tid==0) {
        inv[0]=d0; inv[1]=-d0*s.x*d1; inv[2]=d0*d2*(s.x*d1*t-s.y);
        inv[3]=0; inv[4]=d1; inv[5]=-d1*t*d2;
        inv[6]=0; inv[7]=0; inv[8]=d2;
    }
    """,
)

_qradj = kernel(
    "thin_qr_adj","q g inv","out",
    """
    uint tid=thread_position_in_grid.x, n=q_shape[0];
    float3 h[3]={};
    for(uint i=tid;i<n;i+=32){
        float3 v=float3(g[3*i],g[3*i+1],g[3*i+2]);
        for(int j=0;j<3;j++) h[j]+=q[3*i+j]*v;
    }
    for(int j=0;j<3;j++) h[j]=simd_sum(h[j]);
    h[1].x=h[0].y; h[2].x=h[0].z; h[2].y=h[1].z;
    for(uint i=tid;i<n;i+=32){
        float3 v=float3(g[3*i],g[3*i+1],g[3*i+2]);
        for(int j=0;j<3;j++) v-=q[3*i+j]*h[j];
        out[3*i]=v.x*inv[0]+v.y*inv[1]+v.z*inv[2];
        out[3*i+1]=v.y*inv[4]+v.z*inv[5];
        out[3*i+2]=v.z*inv[8];
    }
    """,
)


def frame(y):
    if not 3<=len(y)<=512 or y.shape[1]!=3:
        raise ValueError("Frame shape")
    @mx.custom_function
    def apply(x):
        return tuple(launch(_qr,[x],{},[x.shape,(3,3)],1,32))
    @apply.vjp
    def backward(_,g,outputs):
        q,inv = outputs
        return launch(_qradj,[q,g[0],inv],{},[q.shape],1,32)[0]
    return apply(y)[0]


_POLAR = """
    float3x3 a;
    for(int j=0;j<3;j++)a[j]=float3(x[3*j],x[3*j+1],x[3*j+2]);
    // The two orientation factors cancel in the aligned coordinates.
    // Carry the determinant sign directly in the inverse transpose.
    float scale=rsqrt(dot(a[0],a[0])+dot(a[1],a[1])+dot(a[2],a[2])+1.e-24f);
    float3x3 r=a*scale;
    float3x3 store[5],dual[5];
    float weights[5];
    for(int k=0;k<5;k++) {
        float3x3 b=float3x3(cross(r[1],r[2]),cross(r[2],r[0]),cross(r[0],r[1]));
        float det=dot(r[0],b[0]);
        float alpha=1.f/copysign(max(abs(det),1.e-20f),det);
        b=b*alpha;
        float br=dot(b[0],b[0])+dot(b[1],b[1])+dot(b[2],b[2]);
        float ar=dot(r[0],r[0])+dot(r[1],r[1])+dot(r[2],r[2]);
        float v=sqrt(sqrt((br+1.e-30f)/(ar+1.e-30f)));
        store[k]=r; dual[k]=b; weights[k]=v;
        r=.5f*(r*v+b*(1.f/v));
    }
"""

_polar = kernel(
    "polar_frame","x","y",
    _POLAR+"""
    for(int i=0;i<3;i++) {
        y[3*i]=r[i].x; y[3*i+1]=r[i].y; y[3*i+2]=r[i].z;
    }
    """,
)
_polaradj = kernel(
    "polar_frame_adj","x seed","out",
    _POLAR+"""
    float3x3 g;
    for(int j=0;j<3;j++)g[j]=float3(seed[3*j],seed[3*j+1],seed[3*j+2]);
    for(int k=4;k>=0;k--){
        r=store[k];
        float v=weights[k];
        float3x3 b=dual[k];
        float ar=0,br=0,z=0;
        for(int j=0;j<3;j++){
            ar+=dot(r[j],r[j]);br+=dot(b[j],b[j]);
            z+=dot(g[j],r[j]-b[j]/(v*v));
        }
        z*=.25f*v;
        float3x3 db=g*(.5f/v) + b*(z/(br+1.e-30f));
        g=g*(.5f*v)-r*(z/(ar+1.e-30f))-b*transpose(db)*b;
    }
    float dotrg=0;
    for(int j=0;j<3;j++)dotrg+=dot(r[j],g[j]);
    g=(g-r*dotrg)*scale;
    for(int i=0;i<3;i++){
        out[3*i]=g[i].x;out[3*i+1]=g[i].y;out[3*i+2]=g[i].z;
    }
    """,
)


def polar(m):
    @mx.custom_function
    def apply(x):
        return launch(_polar,[x],{},[(3,3)],1,1)[0]
    @apply.vjp
    def backward(x,g,_):
        return launch(_polaradj,[x,g],{},[(3,3)],1,1)[0]
    return apply(m)


_horn = kernel(
    "horn_pair","matrix","result",
    """
    float4x4 a, vec=float4x4(1.f);
    for(int j=0;j<4;j++) a[j]=reinterpret_cast<const device float4*>(matrix)[j];
    for(int k=0;k<6;k++) for(int h=1;h<=3;h++){
        float4x4 q=float4x4(0.f);
        for(int i=0;i<4;i++){
            int j=i^h;
            float b=a[j][i],d=a[j][j]-a[i][i];
            float sig=(d==0?(j>i?1.f:-1.f):(d>0?1.f:-1.f));
            float t=2.f*b*sig/(abs(d)+sqrt(d*d+4.f*b*b+1.e-30f));
            float c=rsqrt(1.f+t*t);
            q[i][i]=c;q[j][i]=c*t;
        }
        a=transpose(q)*a*q;
        a=.5f*(a+transpose(a));
        vec=vec*q;
    }
    int j=0;
    for(int i=1;i<4;i++)if(a[i][i]>a[j][j])j=i;
    for(int i=0;i<4;i++) result[i]=vec[j][i];
    """,
)


def horn(a):
    return launch(_horn,[a],{},[(4,)],1,1)[0]

