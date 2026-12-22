// (c) 2026 Vlad-Andrei Pomirleanu
// This kernel is the body of the vectorized scoring operation.
    uint group=threadgroup_position_in_grid.x, tid=thread_position_in_threadgroup.x;
    uint key=ids[group],n=order[0];
    uint p=(key>>20)*32,q=((key>>10)&1023)*32,r=(key&1023)*32;
    threadgroup float ab[1024],ac[1024],bc[1024];
    threadgroup uint sums[8];
    for(uint t=tid;t<1024;t+=256){
        uint i=p+t/32,j=q+t%32,k=r+t%32,b=q+t/32;
        ab[t]=(i<j&&j<n)?d[i*(2*n-1-i)/2+j-i-1]:0.f;
        ac[t]=(i<k&&k<n)?d[i*(2*n-1-i)/2+k-i-1]:0.f;
        bc[t]=(b<k&&k<n)?d[b*(2*n-1-b)/2+k-b-1]:0.f;
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    uint v=0;
    for(uint t=tid;t<1024;t+=256){
        uint a=t/32,b=t%32;
        if(p+a>=q+b||q+b>=n)continue;
        float x=ab[t];
        for(uint k=0;k<32;k++){
            float y=ac[a*32+k],z=bc[b*32+k];
            bool bad=x>y+z||y>x+z||z>x+y;
            v+=uint(bad && r+k<n && r+k>q+b);
        }
    }
    v=simd_sum(v);
    if((tid%32)==0)sums[tid/32]=v;
    threadgroup_barrier(mem_flags::mem_threadgroup);
    if(tid==0){uint total=0;for(uint i=0;i<8;i++)total+=sums[i];out[group]=total;}
