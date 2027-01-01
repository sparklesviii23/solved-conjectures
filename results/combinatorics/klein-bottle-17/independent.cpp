// Independent unsigned 64-bit transfer by separate child products.
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <algorithm>
#include <cassert>
using namespace std;
using Z=uint64_t;
// With no modulus, unsigned wraparound implements Z/(2^64).
Z modulus_value=0;
inline Z add(Z a,Z b){
    Z t=a+b;
    return t>=modulus_value?t-modulus_value:t;
}
[[maybe_unused]] Z multiply(Z a,Z b){
    if(!modulus_value)return a*b;
    return (unsigned __int128)a*b%modulus_value;
}

int f[36];
void advance(Z*x,Z*tmp,int w){
    if(w==0)return;
    if(w==1){Z a=*x;*x=add(*x,x[1]);x[1]=a;return;}
    int d=f[w-1],m=f[w-2];
    Z *b=x+d;
    advance(x,tmp,w-1);advance(b,tmp,w-2);
    copy_n(x,m,tmp);
    for(int i=0;i<d;i++)x[i]=add(x[i],b[i%m]);
    copy_n(tmp,m,b);
}
// The jth lexicographic legal word.
Z label(int w,int j){
    Z z=0;
    while(w>0){
        if(j<f[w-1]){--w;continue;}
        j-=f[w-1];
        z|=Z(1)<<(w-1);w-=2;
    }
    return z;
}
Z reversed(Z x,int w){Z y=0;for(int j=0;j<w;j++)y|=((x>>j)&1)<<(w-1-j);return y;}
Z answer(int n){
    vector<Z>x(f[n]),tmp(f[n]),word(f[n]);vector<int>banned;
    vector<bool> seen(f[n]);
    for(int j=0;j<f[n];j++){
        Z z=word[j]=label(n,j);
        if((z&1)&&(z>>(n-1))){banned.push_back(j);seen[j]=true;}
    }
    auto shift=[&](Z z){return (z>>1)|((z&1)<<(n-1));};
    auto index=[&](Z z){
        auto it=lower_bound(word.begin(),word.end(),z);
        assert(it!=word.end()&&*it==z);
        return int(it-word.begin());
    };
    Z total=0;
    for(int j=0;j<f[n];j++)if(!seen[j]){
        fill(x.begin(),x.end(),0);x[j]=1;
        for(int i=0;i<n;i++){
            advance(x.data(),tmp.data(),n);
            for(int t:banned)x[t]=0;
        }
        // Rotate the input by -k and move that rotation to the output.
        // Reversal then makes the output offset 2k. Keep multiplicities.
        Z a=word[j],b=reversed(a,n);
        do{
            seen[index(a)]=true;
            total=add(total,x[index(b)]);
            a=shift(a);b=shift(shift(b));
        }while(a!=word[j]);
    }
    return total;
}
int main(int argc,char**argv){
    assert(argc>=2);int n=atoi(argv[1]);assert(n>=2&&n<=17);
    f[0]=1;f[1]=2;for(int i=2;i<=34;i++)f[i]=f[i-1]+f[i-2];
    if(argc==2)cout<<n<<" "<<answer(n)<<endl;
    for(int k=2;k<argc;k++){
        modulus_value=stoull(argv[k]);
        assert(modulus_value>1&&modulus_value<(Z(1)<<62));
        cout<<n<<" "<<modulus_value<<" "<<answer(n)<<endl;
    }
}
