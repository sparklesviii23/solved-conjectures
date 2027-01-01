#define LIBRARY_ONLY
#include "solve.cpp"
using Key=uint16_t;
using Entry=uint64_t;
struct Move{Key key;Byte rank,choice;};
struct Step{Row a[R],b[R];};
Step history[160];
constexpr Key key(int x,int y,int s,bool reply){
    return (x<<9)|(y<<4)|(s<<1)|int(reply);
}
inline bool won(const Row* a,int x,int y,int s){
    return a[x][y]&bit(s);
}
vector<Entry> states,nexts;
unsigned long long ntotal=0;
Byte firstSeen[1<<14]={};
void emit(int i,Key z){
    nexts.push_back((Entry(i)<<14)+z);
}
void solveBoard(FILE* out,Mask w,size_t lo,size_t hi,int rem,const Index& idx,const Record* child){
    Layout L(w);
    Local loc; loc.start(L,w,rem,idx,child);
    int h=0;
    for(;;){
        loc.first(L);
        bool changed=loc.second(L); ++h;assert(h<=127);
        memcpy(history[h].a,loc.A,R*sizeof(Row));memcpy(history[h].b,loc.B,R*sizeof(Row));
        if(!changed)break;
    }
    vector<Key> q;
    auto push=[&](Key z){if(!firstSeen[z]){firstSeen[z]=1;q.push_back(z);}};
    for(size_t t=lo;t<hi;t++)push(states[t]&16383);
    vector<Move> data;
    for(size_t at=0;at<q.size();at++){
        Key z=q[at]; int x=z>>9,y=z>>4&31,s=z>>1&7,b=z&1;
        assert(x!=y && x<R && y>=W && s<=rem && rem-s<=stock);
        assert((L.south&bit(x))&&(L.north&bit(y)));
        int rank=1;
        while(rank<=h&&!won(b?history[rank].b:history[rank].a,x,y,s))++rank;
        assert(rank<=h);
        int a=b?y:x,other=b?x:y;
        U options=L.edge[a];
        if(options&bit(other))options=(options^bit(other))|L.jumps(a,other);
        bool got=false;int choice=255;
        for(U t=options;t;t&=t-1){
            int d=__builtin_ctz(t);
            if(!b){
                if(d>=R||won(history[rank-1].b,d,y,s)){
                    if(d<R)push(key(d,y,s,1));
                    choice=d;got=true;break;
                }
            }else{
                assert(d>=W&&won(history[rank].a,x,d,s));
                push(key(x,d,s,0));got=true;
            }
        }
        if((b||!got)&&(b?rem-s:s)>0){
            for(int j=0;j<F;j++)if(!(w&ban[j])){
                Mask v=w|(ONE<<j),f=reflect(v);
                int i=idx.get(min(v,f)),xx=v>f?mirror(x):x,yy=v>f?mirror(y):y;
                auto& dest=child[i];
                if(!(dest.south&bit(xx))||!(dest.north&bit(yy)))continue;
                if(!b){
                    if(won(dest.B,xx,yy,s-1)){
                        emit(i,key(xx,yy,s-1,1));choice=N+j;got=true;break;
                    }
                }else{
                    assert(won(dest.A,xx,yy,s));emit(i,key(xx,yy,s,0));got=true;
                }
            }
        }
        assert(got);
        data.push_back({z,Byte(rank*2-1+b),Byte(choice)});
    }
    for(Key z:q)firstSeen[z]=0;
    assert(data.size()<65536);
    uint16_t n=data.size();
    fwrite(&w,sizeof(w),1,out);fwrite(&n,sizeof(n),1,out);fwrite(data.data(),sizeof(Move),n,out);
    ntotal+=n;
}
int main(int argc,char**argv){
    assert(argc==4);
    stock=atoi(argv[1]);directory=argv[2];setup();
    FILE* out=fopen(argv[3],"wb");assert(out);
    auto begin=chrono::steady_clock::now();
    states.push_back(key(W/2,R+W/2,stock,0));
    for(int k=0;k<=2*stock && !states.empty();k++){
        Index idx; idx.init(layer[k+1]);
        auto child=mapped(k+1,false);
        sort(states.begin(),states.end());nexts.clear();
        size_t cnt=0;
        for(size_t i=0;i<states.size();){
           U j=states[i]>>14;
           size_t stop=i+1;while(stop<states.size() && states[stop]>>14==j)stop++;
           solveBoard(out,layer[k][j],i,stop,2*stock-k,idx,child);
           i=stop;++cnt;
        }
        release(child,k+1);
        printf("k %d boards %zu seeds %zu total %llu seconds %.2f\n",k,cnt,states.size(),ntotal,chrono::duration<double>(chrono::steady_clock::now()-begin).count());fflush(stdout);
        nexts.swap(states);
    }
    assert(states.empty());
    int result=fclose(out);assert(!result);
}
