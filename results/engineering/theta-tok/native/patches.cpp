// (c) 2026 Vlad-Andrei Pomirleanu
#include "lifting.hpp"
#include <vector>

// Form connected, bounded surface patches by stable vertex-order breadth first search.
extern "C" int tk_patches(int n,int m,const int* a,const int* b,int width,int* map) {
    if(n<=0 || m<0 || width<2 || width>64 || n>1048576 || m>64000000) return -1;
    try {
        std::vector<int> start(n+1),edges(2*m);
        for(int i=0;i<m;i++) {
            if(unsigned(a[i])>=unsigned(n) || unsigned(b[i])>=unsigned(n)) return -2;
            ++start[a[i]+1]; ++start[b[i]+1];
        }
        for(int i=1;i<=n;++i) start[i]+=start[i-1];
        auto fill=start;
        for(int i=0;i<m;i++) {
            edges[fill[a[i]]++]=b[i];
            edges[fill[b[i]]++]=a[i];
        }
        std::fill_n(map,n,-1);
        int q[64],count=0;
        for(int i=0;i<n;++i) if(map[i]<0) {
            q[0]=i;map[i]=count;
            int k=1;
            for(int j=0;j<k && k<width;++j) {
                int row=q[j];
                for(int h=start[row];h<start[row+1] && k<width;++h) {
                    int v=edges[h];
                    if(map[v]<0) {map[v]=count;q[k++]=v;}
                }
            }
            ++count;
        }
        return count;
    } catch(...) {return -3;}
}
