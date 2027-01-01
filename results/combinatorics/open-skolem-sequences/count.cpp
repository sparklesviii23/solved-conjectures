#include <iostream>
using namespace std;

using Bits=unsigned;
long long ways[11];
void visit(Bits freeMask, Bits occupied, int pairs) {
    if (!freeMask) { ++ways[pairs]; return; }
    int first=__builtin_ctz(freeMask);
    Bits rest=freeMask&(freeMask-1);
    visit(rest,occupied,pairs);
    Bits candidates=(rest>>first)&~occupied;
    while (candidates) {
        Bits step=candidates&-candidates;
        visit(rest^(step<<first),occupied|step,pairs+1);
        candidates^=step;
    }
}
int main() {
    for (int n=1;n<=19;++n) {
        visit((1u<<n)-1,0,0);
        long long a=0;
        for (int j=0;j<=n/2;++j) {
            cout<<ways[j]<<" ";
            a+=ways[j];
            ways[j]=0;
        }
        cout<<a<<endl;
    }
}
