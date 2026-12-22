# (c) 2026 Vlad-Andrei Pomirleanu
"""Integral of compact, nonnegative source channels, with both spatial derivatives."""
from functools import lru_cache
import mlx.core as mx
from .geometry import RADII

# A channel uses a translated quadratic ball. Its normalized autocorrelation at t=r/R
# is (1-t)^4 (1+4t+3t^2+3t^3/4) for 0<=t<1, and zero otherwise.
@lru_cache(None)
def kernel(op,fixed):
    head="""
    uint row=thread_position_in_grid.x>>5;
    uint lane=thread_position_in_grid.x&31;
    uint i=row+first[0];
    float3 xi=float3(x[3*i],x[3*i+1],x[3*i+2]);
    int cellid=cell[i];
    int nb=ranges_shape[1];
    """
    if op in ('pull','curve'):head+='float3 total(0.0f);\n'
    else:head+='''
    float total[8]={};
    '''
    if op=='push':head+='float3 ui=float3(aux[3*i],aux[3*i+1],aux[3*i+2]);\n'
    head+="""
    for(int id=0;id<nb;id++){
        int ptr=2*(cellid*nb+id);
        int start=ranges[ptr],stop=ranges[ptr+1];
        if(stop==start)break;
        for(int p=start+lane;p<stop;p+=32){
            uint j=perm[p];
            float3 d=xi-float3(x[3*j],x[3*j+1],x[3*j+2]);
            float r2=dot(d,d);
            if(i==j||r2>=1600.f)continue;
            float r=sqrt(r2);
    """
    if op=='push':head+='float s=dot(d,ui-float3(aux[3*j],aux[3*j+1],aux[3*j+2]));\n'
    if op=='curve':head+='float3 du=float3(vec[3*i],vec[3*i+1],vec[3*i+2])-float3(vec[3*j],vec[3*j+1],vec[3*j+2]);float g=0.f;\n'
    if op=='pull':head+='float g=0.0f;\n'
    for k in reversed(range(8)):
        inv=1/RADII[k]
        head+=f"""
        if(r<{RADII[k]}f){{
            float t=r*{inv:.13f}f;
            float c=1.0f-t;
            float a=c*c*c;
        """
        if op=='act':
            head+=f'float f=a*c*(1.f+t*(4.f+t*(3.f+.75f*t)));total[{k}]+=f*src[j*8+{k}];\n'
        else:
            head+=f'float f={-1.75*inv*inv:.14f}f*a*(8.f+t*(9.f+3.f*t));\n'
            if op=='push':head+=f'total[{k}]+=s*f*src[j*8+{k}];\n'
            if op=='curve':head+=f'float beta=src[i*8+{k}]*aux[j*8+{k}]+aux[i*8+{k}]*src[j*8+{k}];total+=du*(f*beta);g+=dot(d,du)*beta*{1.75*inv**3:.14f}f*c*c*(3.f*(8.f+t*(9.f+t*3.f))-c*(9.f+6.f*t))/max(r,1.e-19f);\n'
            if op=='pull':head+=f'g+=f*(src[i*8+{k}]*aux[j*8+{k}]+aux[i*8+{k}]*src[j*8+{k}]);\n'
        head+='}\n'
    if op=='curve':head+='total+=g*d;\n'
    elif op=='pull':head+='total+=g*d;\n'
    head+='}}\n'
    out=3 if op in ('pull','curve') else 8
    for k in range(out):
        if fixed:
            head+=f'''{{
              long a=long(rint(total[{k}]*4398046511104.f));
              for(int h=16;h>0;h>>=1){{
                 uint2 z=as_type<uint2>(a);
                 uint2 b=simd_shuffle_xor(z,ushort(h));
                 a+=as_type<long>(b);
              }}
              if(lane==0)ans[row*{out}+{k}]=float(a)*(1.f/4398046511104.f);
            }}'''
        else:
            head+=f'{{float a=simd_sum(total[{k}]);if(!lane)ans[row*{out}+{k}]=a;}}\n'
    return mx.fast.metal_kernel(name='ball_'+op+str(int(fixed)),input_names=['x','src','aux','perm','cell','ranges','first','vec'],
        output_names=['ans'],source=head,compile_options={'math_mode':'safe'})
def run(op,x,src,aux,grid,fixed=False,first=0,count=None,vec=None):
    if count is None:count=len(x)
    return kernel(op,fixed)(inputs=[x,src,aux,*grid,mx.array([first],dtype=mx.int32),x if vec is None else vec],
             grid=(count*32,1,1),threadgroup=(128,1,1),output_shapes=[(count,3 if op in ('pull','curve') else 8)],
             output_dtypes=[mx.float32])[0]

@lru_cache(None)
def api(fixed):
    @mx.custom_function
    def act(x,s,grid):
        return run('act',x,s,x,grid,fixed)
    @mx.custom_function
    def pull(x,s,v,grid):
        return run('pull',x,s,v,grid,fixed)
    @mx.custom_function
    def push(x,s,u,grid):
        return run('push',x,s,u,grid,fixed)
    def zeros(grid):return tuple(mx.zeros_like(t) for t in grid)
    @act.vjp
    def avp(args,bar,result):
        x,s,grid=args
        return pull(x,s,bar,grid),act(x,bar,grid),zeros(grid)
    @act.jvp
    def ajp(args,tangent):
        x,s,grid=args;dx,ds,_=tangent
        if ds is None:return push(x,s,dx,grid)
        if dx is None:return act(x,ds,grid)
        return push(x,s,dx,grid)+act(x,ds,grid)
    @pull.vjp
    def pvp(args,bar,result):
        x,s,v,grid=args
        return run('curve',x,s,v,grid,fixed,vec=bar),push(x,v,bar,grid),push(x,s,bar,grid),zeros(grid)
    @push.vjp
    def uvp(args,bar,result):
        x,s,u,grid=args
        return run('curve',x,s,bar,grid,fixed,vec=u),push(x,bar,u,grid),pull(x,s,bar,grid),zeros(grid)
    return act,pull,push
