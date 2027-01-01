#include <cstdio>
#include <cstdint>
#include <cassert>
#include <cstdlib>
#include <unordered_map>
using namespace std;
using Key=uint64_t;
using Count=unsigned __int128;
struct Search {
    unordered_map<Key,Count> dest;
    int n;
    void push(Key queue,Key out,int left,int remain,Count weight){
        if(!left){
            Count &t=dest[out];
            assert(t+weight>=t);t+=weight;
            return;
        }
        Key x=queue&15;
        if(x){push(queue>>4,out|((x-1)<<(4*(n-left))),left-1,remain,weight);return;}
        for(int m=0;m<remain&&m<left;m++){
            if((queue>>(4*m))&15)break;
            push(queue>>(4*(m+1)),out|(Key(m)<<(4*(n-left+m))),left-1-m,remain,weight);
        }
    }
    void run(){
        unordered_map<Key,Count> states;
        states[0]=1;
        for(int r=0;r<n;r++){
            dest.clear();
            for(auto p:states)push(p.first,0,n,n-r,p.second);
            states.swap(dest);
            if(r==n-2){
                Count bands[13]={};
                for(auto p:states){
                    int j=__builtin_popcountll(p.first);
                    assert(j<=n && bands[j]+p.second>=bands[j]);
                    bands[j]+=p.second;
                }
                for(int j=0;j<=n;j++){
                    Count b=bands[j];
                    printf("tails %d %016llx%016llx\n",j,(unsigned long long)(b>>64),(unsigned long long)b);
                }
            }
            Count total=0;
            for(auto p:states){assert(total+p.second>=total);total+=p.second;}
            printf("%d %d %zu %016llx%016llx\n",n,r+1,states.size(),(unsigned long long)(total>>64),(unsigned long long)total);
            fflush(stdout);
        }
        assert(states.size()==1 && states.count(0));
    }
};
int main(int argc,char**argv){
    Search task;task.n=argc>1?atoi(argv[1]):12;
    assert(1<=task.n&&task.n<=12);
    task.run();
}
