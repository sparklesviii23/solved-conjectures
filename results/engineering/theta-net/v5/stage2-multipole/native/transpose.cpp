// (c) 2026 Vlad-Andrei Pomirleanu
// Stable reverse traversal of the 16-neighbor projection, in target then slot order.
#include <cstdint>
extern "C" int transpose_rows(int rows,int n,int d,const int* j,const float* x,float* y) {
    if(rows<=0 || rows>4096 || n>1048576 || (d!=40 && d!=16))return 1;
    for(int s=0;s<rows*16;s++) {
        int p=j[s];
        if(p<0 || p>=n)return 2;
        for(int k=0;k<d;k++)y[p*d+k]+=x[s*d+k];
    }
    return 0;
}
