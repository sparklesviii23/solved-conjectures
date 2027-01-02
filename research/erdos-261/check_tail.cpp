// Verify both subsequent midpoint visits and the orientation of the last step
// using the strict positive remainder instead of the folded recurrence.
#include <initializer_list>
#include <cstdio>
#include <cstdint>
int main(){
    using W=uint64_t;
    constexpr W K=68719476736ULL, h=17155532146ULL, H=353617531486ULL;
    constexpr W A=129465909326ULL, B=212089391806ULL;
    W r=(K+2-h)/2;
    W k=K;
    for(W target:{A,B,H-1}){
        while(k<target){
            ++k;
            W y=r+r;
            r=y>k?y-k:y;
        }
        std::printf("%llu %llu\n",(unsigned long long)k,(unsigned long long)r);
        std::fflush(stdout);
        if(k!=H-1 && 2*r!=k+2)return 1;
    }
    if(2*r!=H && 2*r!=H+2)return 1;
    std::puts("PASS two splits and final unit hit");
}
