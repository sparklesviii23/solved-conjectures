// count D'(n): distinct partitions with >=3 parts and pairwise distinct triple products; compare with q(n-3)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int N; long long cnt[400]; int parts[64]; int np;
// incremental check: products stored in hash set per depth (small sizes) -> use sorted list check
long long prods[40000]; int npr;
int addpart(int x){ // add triple products x*a*b for pairs a<b in parts; check collisions with existing
  int start=npr;
  for(int i=0;i<np;i++)for(int j=i+1;j<np;j++){
    long long v=(long long)x*parts[i]*parts[j];
    for(int k=0;k<npr;k++) if(prods[k]==v){ npr=start; return 0;}
    prods[npr++]=v;
  }
  return 1;
}
void rec(int rem,int maxp,int sum){ // parts in decreasing order
  if(rem==0){ if(np>=3) cnt[sum]++; return;}
  for(int x=(maxp<rem?maxp:rem); x>=1; x--){
    // need distinct parts below x summing to rem-x: max sum x(x-1)/2
    if((long long)x*(x+1)/2 < rem) break;
    int save=npr;
    if(!addpart(x)) continue;
    parts[np++]=x; rec(rem-x,x-1,sum); np--; npr=save;
  }
}
int main(int c,char**v){N=atoi(v[1]);
  long long q[400]={0}; q[0]=1;
  for(int k=1;k<=N;k++) for(int n=N;n>=k;n--) q[n]+=q[n-k];
  for(int n=3;n<=N;n++){ memset(cnt,0,sizeof cnt); np=0;npr=0; rec(n,n,n);
    printf("%d D'=%lld q(n-3)=%lld %s\n",n,cnt[n],q[n-3],cnt[n]<=q[n-3]?"ok":"FAIL"); fflush(stdout);}
}
