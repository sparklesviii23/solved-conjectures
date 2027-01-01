#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
#include <cassert>
#include <algorithm>
#include <ctime>
using namespace std;
using U=uint64_t;
struct Key {
    U p,q;
    bool operator==(const Key& k)const{return p==k.p && q==k.q;}
};
constexpr U ones=0x1111111111111111ULL;
constexpr U nz(U x){return (x|(x>>1)|(x>>2)|(x>>3))&ones;}
constexpr U same(U x){return ones^nz(x^(x>>4));}
constexpr U label(U x,int i){return (x>>(4*i))&15;}
constexpr U block(U x,int i){return (ones^nz(x^(label(x,i)*ones)));}
U join(U x,int i,int j){
    U a=label(x,i),b=label(x,j);
    if(a==b)return x;
    U group=block(x,a>b?i:j);
    return x^((a^b)*group);
}
// Detach the site, maintaining least indices as labels.
U cut(U x,int i){
    U a=label(x,i);
    if(a!=U(i))return x^((a^i)<<(4*i));
    U rest=block(x,i)&~(1ULL<<(4*i));
    if(rest==0)return x;
    return x^(rest*((__builtin_ctzll(rest)/4)^i));
}
struct Stage{
    vector<Key> states;
    vector<uint32_t> slots,edges,offsets;
    U hash(Key x){
        U t=(x.p*0x83a2e8c19fb71c0bULL)^(x.q*0x3916f43b23ce90bdULL);
        t^=t>>30;t*=0xbf58476d1ce4e5b9ULL;
        return t^(t>>31);
    }
    void grow(){
        slots.assign(max<size_t>(64,2*slots.size()),0);
        size_t m=slots.size()-1;
        for(uint32_t j=0;j<states.size();j++){
            size_t i=hash(states[j])&m;
            while(slots[i])i=(i+1)&m;
            slots[i]=j+1;
        }
    }
    uint32_t index(Key x){
        if(10*states.size()>=7*slots.size())grow();
        size_t m=slots.size()-1,i=hash(x)&m;
        while(slots[i]){
            if(states[slots[i]-1]==x)return slots[i]-1;
            i=(i+1)&m;
        }
        slots[i]=states.size()+1;
        states.push_back(x);
        return states.size()-1;
    }
};
constexpr uint32_t neg=1U<<31;
void extend(int n,int c,Stage& src,Stage& dst){
    if(src.offsets.empty())src.offsets.push_back(0);
    U keep=ones&((1ULL<<(4*(n-1)))-1);
    keep&=~(1ULL<<(4*c));
    if(c)keep&=~(1ULL<<(4*(c-1)));
    for(size_t j=src.offsets.size()-1;j<src.states.size();j++){
        Key k=src.states[j];
        U forbid=keep&~same(k.p);
        auto horizontal=[&](U p,U q,uint32_t sign){
            if(same(q)&forbid)return;
            if(!c||label(q,c)!=label(q,c-1))src.edges.push_back(dst.index({p,q})|sign);
            if(c){
                U qq=join(q,c,c-1);
                if(!(same(qq)&forbid))src.edges.push_back(dst.index({join(p,c,c-1),qq})|sign);
            }
        };
        bool stays=block(k.p,c)!=(1ULL<<(4*c));
        U pp=cut(k.p,c);
        auto vertical=[&](U q,uint32_t sign){
            horizontal(k.p,q,sign); // take edge
            if(stays||block(q,c)==(1ULL<<(4*c)))horizontal(pp,cut(q,c),sign);
            if(stays)horizontal(pp,q,sign^neg); // mark edge
        };
        vertical(k.q,0);
        if(c+1<n && label(k.p,c)!=label(k.p,c+1))
            vertical(join(k.q,c,c+1),neg);
        src.offsets.push_back(src.edges.size());
    }
}
#ifndef LIMBS
#define LIMBS 5
#endif
struct Value {
    U a[LIMBS]={};
    void add(const Value& b,bool minus=false){
        unsigned __int128 z=minus;
        U sign=minus?~U(0):U(0);
        for(int i=0;i<LIMBS;i++){
            z+=a[i];z+=b.a[i]^sign;
            a[i]=z;z>>=64;
        }
    }
    void print(){
        for(int i=LIMBS-1;i>=0;i--)printf("%016llx",(unsigned long long)a[i]);
    }
};
int main(int argc,char**argv){
    assert(argc>=2);
    int n=atoi(argv[1]),h=argc>2?atoi(argv[2]):n;
    assert(2<=n&&n<=13&&h>=1);
    Stage s[14];
    for(int mask=0;mask<(1<<(n-1));mask++){
        U p=~U(0)<<(4*n),a=0;
        for(int i=1;i<n;i++){if((mask>>(i-1))&1)a=i;p|=a<<(4*i);}
        s[0].index({p,p});
    }
    vector<Value> v(s[0].states.size()),w;
    for(auto& x:v)x.a[0]=1;
    for(int r=1;;r++){
        Value result;
        for(size_t j=0;j<v.size();j++)if(s[0].states[j].p==s[0].states[j].q)result.add(v[j]);
        printf("%d %d ",n,r);result.print();puts("");fflush(stdout);
        if(r==h)break;
        size_t before=v.size();
        bool stable=true;
        for(int c=0;c<n;c++){
            Stage &a=s[c],&b=s[(c+1)%n];
            if(a.offsets.size()!=1+a.states.size()){
                stable=false;extend(n,c,a,b);
            }
            w.assign(b.states.size(),{});
            for(size_t j=0;j<v.size();j++){
                for(uint32_t i=a.offsets[j];i<a.offsets[j+1];i++){
                    uint32_t t=a.edges[i];
                    w[t&~neg].add(v[j],t&neg);
                }
            }
            swap(v,w);
            if(!stable)fprintf(stderr,"%d %d %zu -> %zu %zu edges %.2fs\n",r,c,a.states.size(),v.size(),a.edges.size(),double(clock())/CLOCKS_PER_SEC);
        }
        if(stable || v.size()==before){
            for(int c=0;c<n;c++){
                vector<uint32_t>().swap(s[c].slots);
                if(c)vector<Key>().swap(s[c].states);
            }
            // all newly reached states have successors in the next stage
            for(int z=r+1;z<=h;z++){
                Value ans;
                for(size_t j=0;j<v.size();j++)if(s[0].states[j].p==s[0].states[j].q)ans.add(v[j]);
                printf("%d %d ",n,z);ans.print();puts("");fflush(stdout);
                if(z==h)break;
                for(int c=0;c<n;c++){
                    Stage &a=s[c],&b=s[(c+1)%n];
                    w.assign(b.offsets.size()-1,{});
                    for(size_t j=0;j<v.size();j++){
                        for(uint32_t i=a.offsets[j];i<a.offsets[j+1];i++){
                            uint32_t t=a.edges[i];w[t&~neg].add(v[j],t&neg);
                        }
                    }
                    swap(v,w);
                }
            }
            break;
        }
    }
}
