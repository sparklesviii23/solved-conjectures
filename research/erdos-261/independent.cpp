// Second check by complementary remainders, sorted every 128 levels.
// Compile with clang++ -O3 -std=c++17 independent.cpp -o independent
#include <algorithm>
#include <cstdio>
#include <vector>
#include <cstdint>
int main() {
    constexpr uint32_t N=10000000;
    std::vector<uint32_t> v;
    // d = k + 2 - r at level k. A zero residual is kept at d=k+2
    // until the next pruning step.
    for(uint32_t k=2; k<=1500000000; ++k) {
        for(auto &d:v) {
            uint32_t y=d+d;
            d = (y<=k+2 ? y : y-k);
        }
        if(k<=N) v.push_back(2);
        if(k%128==0 || v.size()<=4) {
            std::sort(v.begin(),v.end());
            v.erase(std::unique(v.begin(),v.end()),v.end());
            if(!v.empty() && v.back()==k+2) v.pop_back();
            if(k>=N && v.empty()) {
                std::printf("PASS 2..%u at level %u\n",N,k);
                return 0;
            }
        }
    }
    return 1;
}
