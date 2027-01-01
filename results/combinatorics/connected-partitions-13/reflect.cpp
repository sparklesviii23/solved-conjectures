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
struct Relation {
    U x;
    void merge(int a,int b){
        U u=label(x,a),v=label(x,b);
        if(u==v)return;
        if(u>v)swap(u,v);
        x^=(ones^nz(x^(v*ones)))*(u^v);
    }
    bool isolated(int c)const{return block(x,c)==(1ULL<<(4*c));}
    U forget(int n,int c,bool reflect)const{
        int ren[16]={};
        U out=~U(0)<<(4*n);
        for(int i=0;i<n;++i){
            int pos=reflect?n-i-1:i;
            int k=label(x,pos==c?n:pos);
            if(!ren[k])ren[k]=i+1;
            out|=U(ren[k]-1)<<(4*i);
        }
        return out;
    }
};
void extend(int n,int c,Stage& src,Stage& dst){
    if(src.offsets.empty())src.offsets.push_back(0);
    U keep=ones&((1ULL<<(4*(n-1)))-1);
    keep&=~(1ULL<<(4*c));
    if(c)keep&=~(1ULL<<(4*(c-1)));
    for(size_t j=src.offsets.size()-1;j<src.states.size();j++){
        Key k=src.states[j];
        U forbid=keep&~same(k.p);
        U slot=U(15-n)<<(4*n);
        int right=c+1<n && label(k.p,c)!=label(k.p,c+1);
        for(int up=0;up<=2;++up)for(int left=0;left<=(c>0);++left){
            Relation a{k.p^slot},b{k.q^slot};
            if(left){a.merge(c-1,n);b.merge(c-1,n);}
            if(up==1)a.merge(c,n);
            if(up)b.merge(c,n);
            if(same(b.x)&forbid)continue;
            if(!left && c && label(b.x,c-1)==label(b.x,n))continue;
            U p=a.forget(n,c,c+1==n);
            for(int mark=0;mark<=right;++mark){
                if(mark)b.merge(c,c+1);
                if(a.isolated(c)&&!b.isolated(c))continue;
                if(same(b.x)&forbid)continue;
                if(!left && c && label(b.x,c-1)==label(b.x,n))continue;
                U q=b.forget(n,c,c+1==n);
                src.edges.push_back(dst.index({p,q})|((mark^(up==2))?neg:0));
            }
        }
        src.offsets.push_back(src.edges.size());
    }
}
// Independent residues modulo 2^k-1, gcd(k_i,k_j)=1 for each pair.
constexpr int bits[]={63,62,61,59,55,53};
struct Value{
    U a[6]={};
    void add(const Value& b,bool minus=false){
        for(int i=0;i<6;i++){
            U m=(1ULL<<bits[i])-1;
            U t=a[i]+(minus?m-b.a[i]:b.a[i]);
            a[i]=t>=m?t-m:t;
        }
    }
    void print(){for(U x:a)printf(" %llu",(unsigned long long)x);}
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
    for(auto& x:v)for(U& y:x.a)y=1;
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
