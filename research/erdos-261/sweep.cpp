// Exhaustive positive check of Erdos 261(ii), with orbit merging.
// Build with clang++ -O3 -std=c++17 sweep.cpp -o sweep
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using U = uint32_t;
int main(int argc, char **argv) {
    if (argc != 2) return 2;
    const auto limit = std::strtoull(argv[1], nullptr, 10);
    if(limit < 2 || limit > 100000000) return 2;
    std::vector<U> r, seen(limit+1);
    // At level k, retain a representative of every unfinished start.
    for (U k=2; k<=limit; ++k) {
        for(auto &x:r) {
            x += x;
            if(x>=k) x-=k;
        }
        // Zero stays zero. Identical states at the same level have identical futures.
        if (k%64==0 || k==limit) {
            size_t j=0;
            for(U x:r) if(x && seen[x]!=k) {
                seen[x]=k;
                r[j++]=x;
            }
            r.resize(j);
        }
        r.push_back(k);
        if(k%1000000==0) {std::printf("level %u, %zu active\n",k,r.size()); std::fflush(stdout);}
    }
    U k=limit;
    while(!r.empty()) {
        if(k==UINT32_MAX/2) {std::puts("inconclusive at arithmetic limit"); return 1;}
        ++k;
        for(auto &x:r) {
            x += x;
            if(x>=k) x-=k;
        }
        if(k%256==0 || r.size()<=8) {
            if(r.size()>8) {
                std::sort(r.begin(),r.end());
                r.erase(std::unique(r.begin(),r.end()),r.end());
            }
            r.erase(std::remove(r.begin(),r.end(),0),r.end());
        }
    }
    std::printf("PASS 2..%llu, last checked level %u\n",limit,k);
}
