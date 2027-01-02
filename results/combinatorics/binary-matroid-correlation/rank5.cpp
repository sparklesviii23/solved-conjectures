// Build without -DNDEBUG, e.g. g++ -std=c++17 -O3 rank5.cpp -o check5
#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <array>
#include <string>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>

using namespace std;

using M=uint32_t;
int pop(M a){ return __builtin_popcount(a); }
int low(M a){ return __builtin_ctz(a); }

// A monomial has support a and duplicated elements b, encoded by bit sets.
// Index via combinations with repetition on {4,...,31}.
int binom[36][9];
int indexOf(M a,M b){
    int i=0,k=0;
    for(M u=a;u;u&=u-1){
        int z=low(u);
        k+=binom[z-4+i][i+1]; ++i;
        if((b>>z)&1){k+=binom[z-4+i][i+1]; ++i;}
    }
    return k;
}
bool independent(M set){
    M span=1;
    for(M u=set;u;u&=u-1){
        int z=low(u);
        if((span>>z)&1)return false;
        for(M v=span;v;v&=v-1)span|=M(1)<<(low(v)^z);
    }
    return true;
}
int coefficient(M a,M b,M marks1,M marks2){
    M s=a^b;
    int count=0;
    for(M x=s;;x=(x-1)&s){
        M left=b|x|marks1, right=(a^x)|marks2;
        if(pop(left)==5 && independent(left) && independent(right)) ++count;
        if(!x)break;
    }
    return count;
}
long long bases(M marks,int start=4){
    if(pop(marks)==5)return independent(marks);
    long long n=0;
    for(int z=start;z<32;z++)n+=bases(marks|(M(1)<<z),z+1);
    return n;
}
using Map=array<M,32>;
vector<Map> symmetries(){
    vector<Map> group;
    for(int t:{1,2})for(int a=4;a<32;a++)for(int b=4;b<32;b++)for(int c=4;c<32;c++){
        if(!independent(6|(M(1)<<a)|(M(1)<<b)|(M(1)<<c))||a==b||b==c||a==c)continue;
        Map g;
        for(int i=0;i<32;i++)
            g[i]=M(1)<<(((i&1)?t:0)^((i&2)?(3^t):0)^((i&4)?a:0)^((i&8)?b:0)^((i&16)?c:0));
        group.push_back(g);
    }
    assert(group.size()==21504);
    return group;
}
M imageOf(const Map& g,M a){
    M m=0;
    for(M u=a;u;u&=u-1)m|=g[low(u)];
    return m;
}
int main(){
    for(int n=0;n<=35;n++){
        binom[n][0]=1;
        for(int i=1;i<=min(n,8);i++)binom[n][i]=binom[n-1][i-1]+binom[n-1][i];
    }
    const auto G=symmetries();
    ifstream in("rank5.txt");
    int n,m;
    long long den;
    in>>n>>m>>den;
    assert(in && n==1303 && m==488 && den>0 && den<1000000000000000LL);
    vector<int16_t> id(binom[35][8],-1);
    vector<__int128> budget(n);
    long long A=0,B=0;
    M spike=0;
    for(int z:{4,5,8,9,16,17,30,31})spike|=M(1)<<z;
    vector<bool> inSpike(n);
    for(int i=0;i<n;i++){
        M a,b;in>>a>>b;
        assert(in && !(a&15) && !(b&~a) && pop(a)+pop(b)==8);
        int orbit=0;
        for(auto& g:G){
            M support=imageOf(g,a);
            if(!(support&~spike))inSpike[i]=true;
            auto& label=id[indexOf(support,imageOf(g,b))];
            if(label<0){++orbit;label=i;}
            assert(label==i);
        }
        int p=coefficient(a,b,2,4),q=coefficient(a,b,6,0);
        A+=p*orbit; B+=q*orbit;
        budget[i]=(__int128)den*orbit*(8*p-7*q);
    }
    // Both positive polynomials have been accounted for, coefficient by coefficient.
    assert(A==bases(2)*bases(4) && B==bases(6)*bases(0));
    cout<<n<<" orbits, total product coefficients "<<A<<" and "<<B<<endl;
    for(int j=0;j<m;j++){
        string digits; __int128 factor=0;M a,b;int size;
        in>>digits>>a>>b>>size;
        assert(digits.size()<=21);
        for(char d:digits){assert(d>='0' && d<='9');factor=10*factor+(d-'0');}
        assert(in && factor>0 && !(a&15) && !(b&~a) && size>=1 && size<=10000);
        vector<pair<M,int>> terms(size);
        for(auto& [x,c]:terms){
            in>>x>>c;
            assert(in && !(x&15) && !(x&a) && pop(a)+pop(b)+2*pop(x)==8 && c>=-1000 && c<=1000);
        }
        // At most 10^8 products, each of absolute value <= 10^6. With 488 factors below 10^21 the total stays below 10^38.
        vector<long long> column(n);
        for(auto [x,c]:terms)for(auto [y,d]:terms){
            int i=id[indexOf(a|x|y,b|(x&y))];
            assert(i>=0);
            column[i]+=1LL*c*d;
        }
        for(int i=0;i<n;i++)if(column[i])budget[i]-=(__int128)factor*column[i];
    }
    int tight=0;
    for(int i=0;i<n;i++){
        assert(budget[i]>=0);
        if(budget[i]==0){++tight; assert(inSpike[i]);}
    }
    cout<<m<<" square orbits, "<<tight<<" tight rows. Rank-five inequality verified."<<endl;
}
