// An all-exponents obstruction for m-1 with a bounded number of 1 bits.
// Compile with c++ -std=c++17 -O3 residues.cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using I=int64_t;
const int MAX=8;
using Form=array<int,MAX>;
int power(int a,int e,int p){
    I y=1;
    while(e){
        if(e&1)y=y*a%p;
        a=I(a)*a%p;
        e>>=1;
    }
    return int(y);
}
struct Mod {
    int p,q;
    vector<int> val;
    vector<signed char> symbol;
    void init(int prime,int m){
        p=q=prime;
        while(I(q)*p<=5000000 && power(2,m,q*p)==1) q*=p;
        val.resize(m);
        val[0]=1;
        for(int i=1;i<m;++i)val[i]=2*val[i-1]%q;
        symbol.assign(p,-1);
        symbol[0]=0;
        for(int i=1;i<p;++i)symbol[I(i)*i%p]=1;
    }
    bool check(int d,const Form &a,int s) const {
        int ar[1<<MAX];
        ar[0]=1;
        int u=1, v=q;
        for(int j=0;j<s;j++){
            const int z=val[a[j]];
            for(int i=0;i<1<<j;i++){
                int x=ar[i]+z;
                ar[i+(1<<j)]=x;
                while(x%p==0){
                    v/=p;
                    if(v==1) return true;
                    x/=p;
                }
                u*=symbol[x%p];
            }
        }
        // v = q/p^valuation and we have not reached the modulus.
        int l=q/v, parity=0;
        while(l>1){l/=p;parity^=1;}
        if(d==p)return parity && u==1;
        return !parity && u==symbol[d%p];
    }
};
vector<int> primes;
vector<Mod> filters;
void setup(int m,int old){
    filters.clear();
    for(int p:primes){
        if(power(2,m,p)!=1)continue;
        if(old>1 && power(2,old,p)==1){
            if(I(p)*p>5000000)continue;
            int x=p;
            while(I(x)*p<=5000000 && power(2,old,x*p)==1)x*=p;
            if(I(x)*p>5000000 || power(2,m,x*p)!=1)continue;
        }
        filters.emplace_back();
        filters.back().init(p,m);
    }
    sort(filters.begin(),filters.end(),[](const Mod &a,const Mod &b){
        auto score=[](const Mod &t){return t.p<25 && t.p==t.q ? 2 : (t.p>10000 ? 1:0);};
        return score(a)<score(b);
    });
}
struct Solver{
    int d,s,m,old;
    I visited=0;
    vector<Form> next;
    Form x{};
    void lift(const Form &orig,int j){
        if(j==s){
            visited++;
            for(auto &t:filters)if(!t.check(d,x,s))return;
            auto z=x;
            sort(z.begin(),z.begin()+s);
            next.push_back(z);
            return;
        }
        for(int k=(j>0&&orig[j]==orig[j-1])?x[j-1]:orig[j];k<m;k+=old){
            x[j]=k;lift(orig,j+1);
        }
    }
};
int main(int argc,char**argv){
    const int limit=2000000;
    vector<bool> ok(limit+1,true);
    for(int i=2;i<=limit;++i)if(ok[i]){
        if(i>2)primes.push_back(i);
        if(I(i)*i<=limit)for(int j=i*i;j<=limit;j+=i)ok[j]=false;
    }
    int s=argc>1?atoi(argv[1]):3;
    assert(1<=s && s<=MAX);
    vector<int> ds={73,89,97};
    vector<vector<Form>> possible(3,vector<Form>(1));
    int old=1;
    vector<int> moduli={60,420,1260,2520,5040,55440};
    for(int m:moduli){
        assert(m%old==0);
        setup(m,old);
        bool any=false;
        for(int i=0;i<3;i++){
            if(possible[i].empty())continue;
            Solver S{ds[i],s,m,old};
            for(auto &f:possible[i])S.lift(f,0);
            possible[i].swap(S.next);
            cout<<"bits "<<s<<" value "<<ds[i]<<" period "<<m<<" tested "<<S.visited<<" remaining "<<possible[i].size()<<endl;
            any|=!possible[i].empty();
        }
        if(!any)return 0;
        old=m;
    }
    for(int i=0;i<3;i++)for(auto &a:possible[i]){cout<<ds[i]<<":"; for(int j=0;j<s;j++)cout<<" "<<a[j];cout<<endl;}
    return 0;
}
