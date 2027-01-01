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
Z center(int n,Z forbidden){
    Z sum=0;
    for(int first=0;first<2;first++){
        if((forbidden&1)&&first)continue;
        Z a=!first,b=first;
        for(int i=1;i<n;i++){
            Z c=a+b;
            b=((forbidden>>i)&1)?0:a;a=c;
        }
        sum+=a+(first?0:b);
    }
    return sum;
}
Z answer(int n){
    int w=2*n,mask=(1<<n)-1;
    vector<Z>x(f[w]),tmp(f[w-2]),central(1<<n);
    vector<int> banned,outer;
    if(n%2)for(int j=0;j<=mask;j++)central[j]=center(n,j);
    for(int j=0;j<f[w];j++){
        Z z=label(w,j),a=z>>n,b=z&mask;
        if((z&1)&&(z>>(w-1))){banned.push_back(j);continue;}
        if(!(a&reversed(b,n)))outer.push_back(j);
        x[j]=n%2?central[a|b]:Z(!(a&b));
    }
    for(int row=1;row<n/2;row++){
        advance(x.data(),tmp.data(),w);
        for(int j:banned)x[j]=0;
    }
    Z total=0;for(int j:outer)total=add(total,x[j]);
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
