// (c) 2026 Vlad-Andrei Pomirleanu
// Sparse version-seven contact records. The excluded genomic band is removed
// before track accumulation, edge ranking and coarse restriction.
#include <cstdint>
#include <cstdlib>
#include <cstddef>
#include <cstring>
#include <vector>
#include <utility>
#include <string>
#include <stdexcept>
#include <algorithm>
#include <fstream>
#include <cmath>
#include <zlib.h>

namespace {
struct Cursor {
    uint8_t* v;size_t n,t=0;
    template<class T>T get(){
        T a;
        if(t+sizeof(a)>n)throw std::runtime_error("Truncated block");
        std::memcpy(&a,v+t,sizeof(a));t+=sizeof(a);return a;
    }
};
using Item=std::pair<uint64_t,float>;
struct Contacts {
    const int *x,*y,*pos;
    int nx,ny,n;
    bool cis;
    int *near;
    float *rank;
    double *track;
    int64_t *audit;
    std::vector<Item> items;
    void append(int a,int b,float count){
        if(!std::isfinite(count)||count<=0)return;
        audit[0]++;
        if(a<0||b<0||a>=nx||b>=ny){audit[1]++;return;}
        int i=x[a],j=y[b];
        if(i<0||j<0||i==j){audit[2]++;return;}
        if(i>=n||j>=n)throw std::runtime_error("Bad genomic coordinate");
        if(i>j)std::swap(i,j);
        int delta=std::abs(pos[j]-pos[i]);
        if(cis&&delta>=180000&&delta<=1300000){audit[3]++;return;}
        audit[4]++;
        items.emplace_back((uint64_t(i)<<32)|uint32_t(j),count);
    }
    void update(int i,int j,int delta,float v){
        double* row=track+8*i;
        row[0]+=v;
        if(!cis)row[5]+=v;
        else {
            if(delta<25000)row[1]+=v;
            if(delta>1300000)row[2]+=v;
            if(delta>=25000&&delta<180000)row[3+(j>i)]+=v;
        }
        if(cis&&delta<10000)return;
        int offset=!cis?10:delta<180000?0:6;
        int cap=!cis?2:delta<180000?6:4;
        float* w=rank+12*i+offset;
        int* u=near+12*i+offset;
        int low=0;
        for(int k=0;k<cap;k++){
            if(u[k]==j){w[k]+=v;return;}
            if(w[k]<w[low])low=k;
        }
        if(v>w[low]||(v==w[low]&&j<u[low])){w[low]=v;u[low]=j;}
    }
    void reduce(){
        std::sort(items.begin(),items.end());
        for(size_t h=0;h<items.size();){
            auto key=items[h].first;
            float v=0;
            do{v+=items[h++].second;}while(h<items.size()&&items[h].first==key);
            int i=int(key>>32),j=int(uint32_t(key));
            int delta=std::abs(pos[j]-pos[i]);
            update(i,j,delta,v);update(j,i,delta,v);
            if(cis&&delta<180000){
                track[8*i+6]+=v;track[8*j+6]-=v;
            }
            audit[5]++;
        }
    }
    void read(Cursor &p){
        items.clear();
        int nrec=p.get<int>(),a=p.get<int>(),b=p.get<int>();
        if(nrec<0||nrec>4000000)throw std::runtime_error("Contact count");
        bool wide=p.get<uint8_t>()!=0;
        int type=p.get<uint8_t>();
        auto value=[&](){return wide?p.get<float>():float(p.get<int16_t>());};
        if(type==1){
            int rows=p.get<int16_t>();
            for(int r=0;r<rows;r++){
                int j=p.get<int16_t>()+b,cols=p.get<int16_t>();
                for(int c=0;c<cols;c++){
                    int i=p.get<int16_t>()+a;
                    append(i,j,value());
                }
            }
        }else if(type==2){
            int size=p.get<int>(),width=p.get<int16_t>();
            if(width<1||size<0)throw std::runtime_error("Dense dimensions");
            for(int i=0;i<size;i++)append(a+i%width,b+i/width,value());
        }else throw std::runtime_error("Record encoding");
        if(p.n!=p.t)throw std::runtime_error("Unexpected record suffix");
        reduce();
    }
};
static thread_local std::string hic_err;
}
extern "C" const char* hic_message4(){return hic_err.c_str();}
extern "C" int hic4(const char* path,int ax,int by,int n,int nx,int ny,const int* a,const int* b,
                     const int* pos,int* near,float* rank,double* track,int64_t* stats){
    try{
        std::ifstream f(path,std::ios::binary);
        f.exceptions(std::ios::badbit|std::ios::failbit);
        f.seekg(64);
        int h[8]={};
        f.read((char*)h,sizeof(h));
        if(h[0]!=7||h[1]!=ax||h[2]!=by||h[3]!=(ax==by)||h[4]!=(ax==by?1:250000))
            throw std::runtime_error("Map resolution");
        Contacts m{a,b,pos,nx,ny,n,ax==by,near,rank,track,stats,{}};
        std::vector<uint8_t> bytes,raw(1024*1024);
        for(int j=0;j<h[7];j++){
            int ix,len;
            f.read((char*)&ix,4);f.read((char*)&len,4);
            if(len<0||len>32000000)throw std::runtime_error("Packed length");
            bytes.resize(len);f.read((char*)bytes.data(),len);
            for(;;){
                uLongf length=raw.size();
                int rc=uncompress(raw.data(),&length,bytes.data(),len);
                if(rc==Z_OK){
                    Cursor p{raw.data(),length};
                    m.read(p);break;
                }
                if(rc!=Z_BUF_ERROR||raw.size()>=67108864)throw std::runtime_error("Contact inflation");
                raw.resize(2*raw.size());
            }
            stats[6]++;
        }
        return 0;
    }catch(std::exception& e){hic_err=e.what();return 1;}
}
