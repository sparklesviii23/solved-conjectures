// Build without -DNDEBUG, e.g. g++ -std=c++17 -O3 imbalance.cpp -o checkimbalance
// Binary span, indexing and symmetry helpers are the same as in rank5.cpp.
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
M shift(M x,int h){
    M y=0;
    for(M u=x;u;u&=u-1){
        int z=low(u), p=z>>2;
        int w=z^__builtin_parity(h&p)^(__builtin_parity((h>>3)&p)<<1);
        y|=M(1)<<w;
    }
    return y;
}
void check(const string& filename, int requiredBeta, int requiredEta){
    for(int n=0;n<=35;n++){
        binom[n][0]=1;
        for(int i=1;i<=min(n,8);i++)binom[n][i]=binom[n-1][i-1]+binom[n-1][i];
    }
    const auto G=symmetries();
    ifstream in(filename);
    int n,m,beta,eta;
    long long den;
    in>>n>>m>>den>>beta>>eta;
    assert(in && n==1470 && m>=1 && m<=2000 && den==100000000000000LL);
    assert(beta==requiredBeta && eta==requiredEta);
    vector<int16_t> id(binom[35][8],-1);
    vector<__int128> budget(n);
    long long A=0,B=0,Z=0;
    for(int i=0;i<n;i++){
        M a,b;in>>a>>b;
        assert(in && !(a&15) && !(b&~a) && pop(a)+pop(b)==8);
        int orbit=0;
        for(const auto& g:G){
            auto& label=id[indexOf(imageOf(g,a),imageOf(g,b))];
            if(label<0){++orbit;label=i;}
            assert(label==i);
        }
        int p=coefficient(a,b,2,4),q=coefficient(a,b,6,0);
        int z=coefficient(a,b,2,2)+coefficient(a,b,4,4);
        A+=p*orbit; B+=q*orbit; Z+=z*orbit;
        budget[i]=(__int128)(den/100000)*orbit*(beta*p+eta*z-700000*q);
    }
    assert(A==bases(2)*bases(4) && B==bases(6)*bases(0));
    assert(Z==bases(2)*bases(2)+bases(4)*bases(4));
    cout<<n<<" orbits, total product coefficients "<<A<<", "<<B<<", "<<Z<<endl;
    for(int j=0;j<m;j++){
        string digits; __int128 factor=0; M a,b;int size;
        in>>digits>>a>>b>>size;
        assert(digits.size()<=21);
        for(char d:digits){assert(d>='0' && d<='9');factor=10*factor+(d-'0');}
        bool fourier=(a==1);
        assert(in && factor>0 && size>=1 && size<=5000);
        int ch=0;
        if(fourier){assert(b<64 && size<=357); ch=b; a=b=0;}
        else assert(!(a&15) && !(b&~a));
        vector<pair<M,int>> terms(size);
        for(auto& [x,c]:terms){
            in>>x>>c;
            assert(in && !(x&15) && !(x&a) && pop(a)+pop(b)+2*pop(x)==8 && c>=-1000 && c<=1000);
        }
        // Each column magnitude is at most 25,000,000 times 10^6.
        // With <=2,000 factors below 10^21 the total absolute cost is <=5*10^37.
        vector<long long> column(n);
        for(int h=0;h<(fourier?64:1);h++){
            int sign=__builtin_parity(h&ch)?-1:1;
            for(auto [z,d]:terms){
                M y=fourier?shift(z,h):z;
                for(auto [x,c]:terms){
                    int i=id[indexOf(a|x|y,b|(x&y))];
                    assert(i>=0);
                    column[i]+=1LL*c*d*sign;
                }
            }
        }
        for(int i=0;i<n;i++)if(column[i])budget[i]-=(__int128)factor*column[i];
    }
    for(auto x:budget)assert(x>0);
    cout<<m<<" square orbits, all remainders strictly positive. "
        <<"Verified "<<beta<<" PQ + "<<eta<<" (P^2+Q^2) >= 700000 IS."<<endl;
}

int main(){
    check("imbalance.txt",768091,8432);
    check("balanced.txt",711952,31807);
}
