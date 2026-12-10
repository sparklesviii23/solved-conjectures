#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
#include <cstdint>
using namespace std;
int n,m,d[35],R[35],A[35];int full;vector<int> vol,cap,internal; unsigned long long nodes,good;
bool check(int j){ // all sets including j have only finalized edges induced by vertices <= j+1
  int lim=1<<(j+1);for(int lo=0;lo<(1<<j);lo++){int s=lo|(1<<j);internal[s]=internal[lo]+__builtin_popcount(A[j]&lo);if(internal[s]>cap[s])return false;}return true;}
void rec(int i);
void ms(int i,int j,int req,int mask,int cand) {if(req<0||__builtin_popcount(cand)<req)return;
 if(!req){A[i]|=mask;for(int b=mask;b;b&=b-1){int v=__builtin_ctz(b);A[v]|=1<<i;R[v]--;}
   rec(i+1);for(int b=mask;b;b&=b-1){int v=__builtin_ctz(b);A[v]^=1<<i;R[v]++;}A[i]^=mask;return;}
 if(!cand)return;
 int head=__builtin_ctz(cand),group=0;for(int z=cand;z;z&=z-1){int v=__builtin_ctz(z);if(d[v]==d[head]&&A[v]==A[head]) group|=1<<v;}
 int g=0;while(true){ms(i,j,req,mask|g,cand^group); if(req<=0||g==group)break; g|=(group^g)&-(group^g);req--;}
}
void rec(int i){nodes++;if(i==n){good++;return;}
 if(!check(i))return;
 int cand=0;for(int j=i+1;j<n;j++)if(R[j]&&(d[i]+d[j]>6||d[i]+d[j]>m))cand|=1<<j;
 if(R[i]>__builtin_popcount(cand))return;for(int j=i+1;j<n;j++)if(R[j]>n-1-i)return;
 ms(i,i+1,R[i],0,cand);
}
int main(int ac,char**av){n=atoi(av[1]);full=1<<n;cap.resize(full);vol.resize(full);internal.resize(full);int idx=0;unsigned long long tot=0,gg=0;
 while(scanf("%d",d)!=EOF){for(int j=1;j<n;j++)scanf("%d",d+j); int ds=0;for(int j=0;j<n;j++){ds+=d[j];R[j]=d[j];A[j]=0;} m=ds/2;
 for(int s=1;s<full;s++){vol[s]=vol[s&(s-1)]+d[__builtin_ctz(s)];cap[s]=vol[s]<=m?(vol[s]-1)/6:9999;}
 nodes=good=0;rec(0);tot+=nodes;gg+=good;idx++;if(good){printf("witness at seq %d count%lld\n",idx,good);fflush(stdout);} if(idx%100==0)fprintf(stderr,"%d: %lld\n",idx,tot);}
 fprintf(stderr,"n=%d seq=%d nodes=%lld candidates=%lld\n",n,idx,tot,gg);
}
