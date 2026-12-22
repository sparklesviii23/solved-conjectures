// (c) 2026 Vlad-Andrei Pomirleanu
// Row-major directed edge transpose with a stable reduction order.
#include <cstdint>
#include <cstddef>
extern "C" int accumulate_edges(int n,int rows,int width,int stride,const int* ids,
                                    const float* values,float* out){
    if(n<=0||rows<0||width<1||stride<width) return 1;
    for(int t=0;t<rows;t++){
        int id=ids[t];
        if(unsigned(id)>=unsigned(n))return 2;
        float* p=out+std::size_t(id)*stride;
        const float* q=values+std::size_t(t)*width;
        for(int k=0;k<width;k++)p[k]+=q[k];
    }
    return 0;
}
