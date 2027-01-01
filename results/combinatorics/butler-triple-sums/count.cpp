#include <iostream>
using namespace std;

using Bits=unsigned long long;
int p[15];
int n;
long long extend(int i,unsigned rem,Bits used) {
    if (!rem) {
        if (p[1]>p[n-1]) return 0;
        Bits a=Bits(1)<<(p[n-2]+p[n-1]+1);
        Bits b=Bits(1)<<(p[n-1]+1+p[1]);
        return !(used & (a|b)) && a!=b;
    }
    long long value=0;
    for (unsigned m=rem;m;m&=m-1) {
        p[i]=__builtin_ctz(m);
        Bits b=Bits(1)<<(p[i-2]+p[i-1]+p[i]);
        if (!(used & b)) value+=extend(i+1,rem^(1u<<p[i]),used|b);
    }
    return value;
}
int main() {
    p[0]=1;
    for (n=4;n<=15;++n) {
        long long a=0;
        for (p[1]=2;p[1]<n;++p[1]) {
            auto k=extend(2,((2u<<n)-4)^(1u<<p[1]),0);
            cout<<k<<" ";
            a+=k;
        }
        cout<<a<<endl;
    }
}
