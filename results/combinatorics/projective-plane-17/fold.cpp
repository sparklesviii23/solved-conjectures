// Join opposite rows and propagate legal words on a doubled circumference.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using Z=uint64_t;
using Wide=unsigned __int128;
int f[36];
Z mod;
inline Z plusp(Z a,Z b){Z v=a+b;return v>=mod?v-mod:v;}
inline Z minusp(Z a,Z b){return a>=b?a-b:a+mod-b;}
// Legal path strings group by prefixes 0 and 10.
void transfer(Z *x,int n){
    if(n==0)return;
    if(n==1){Z a=x[0];x[0]=plusp(a,x[1]);x[1]=a;return;}
    Z *b=x+f[n-1];
    for(int j=0;j<f[n-2];j++)x[j]=plusp(x[j],b[j]);
    transfer(x,n-1);transfer(b,n-2);
    for(int j=0;j<f[n-2];j++)b[j]=minusp(x[j],b[j]);
}
void labels(vector<Z>&v,int w,Z word){
    if(w==0){v.push_back(word);return;}
    labels(v,w-1,word);
    labels(v,max(0,w-2),word|(Z(1)<<(w-1)));
}
Z reverse_bits(Z x,int n){Z y=0;while(n--){y=2*y+(x&1);x>>=1;}return y;}
Z count(int n){
    int w=2*n, mask=(1<<n)-1;
    vector<Z> words;words.reserve(f[w]);labels(words,w,0);
    vector<Z>x(words.size());
    auto valid=[&](Z z){return !(z&1) || !(z>>(w-1));};
    for(size_t j=0;j<x.size();j++){
        Z z=words[j],a=z>>n,b=z&mask;
        b=reverse_bits(b,n);
        x[j]=valid(z) && !(a&b);
    }
    for(int row=1;row<n/2;row++){
        transfer(x.data(),w);
        for(size_t j=0;j<x.size();j++)if(!valid(words[j]))x[j]=0;
    }
    // Count possible middle rows on odd boards by the subset transform.
    vector<Z> choices(1<<n);
    if(n%2){
        for(int z=0;z<=mask;z++)
            choices[z]=!(z&(z>>1)) && (!(z&1)||!(z>>(n-1)));
        for(int bit=1;bit<=mask;bit*=2)for(int z=0;z<=mask;z++)
            if(z&bit)choices[z]+=choices[z^bit];
    }
    Wide ans=0;
    for(size_t j=0;j<x.size();j++){
        Z a=words[j]>>n,b=words[j]&mask;
        ans+=Wide(x[j])*(n%2?choices[mask^(a|b)]:Z(!(a&b)));
    }
    return ans%mod;
}
int main(int argc,char **argv){
    assert(argc>=3);
    int n=atoi(argv[1]);assert(2<=n&&n<=17);
    f[0]=1;f[1]=2;for(int i=2;i<=34;i++)f[i]=f[i-1]+f[i-2];
    for(int k=2;k<argc;k++){
        mod=stoull(argv[k]);assert(mod>1&&mod<(Z(1)<<62));
        cout<<n<<" "<<mod<<" "<<count(n)<<endl;
    }
}
