/* chk.c: independent checker. Reads binary pairs (F,G) of uint64 from stdin. Verifies:
   F subset G, |F| >= d, |G| = k, G within Z_n; every set S with d <= |S| <= k-1 lies in exactly one
   interval; no k-set is the top of two intervals. Then the k-sets not used as tops are singletons, and
   the family is a partition of {S : d <= |S| <= k} into intervals with tops of size k.
   Every member is marked in a per-level bitmap indexed by colex rank (computed bit by bit).
   usage: chk n d k < pairs */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64;
static long long C[66][66]; static int n,d,k;
static long long rank_(u64 S){ long long r=0; int i=0; for(int b=0;b<n;b++) if(S>>b&1){ i++; r+=C[b][i]; } return r; }
int main(int argc,char**argv){ n=atoi(argv[1]); d=atoi(argv[2]); k=atoi(argv[3]);
  for(int i=0;i<66;i++){C[i][0]=1; for(int j=1;j<=i;j++) C[i][j]=C[i-1][j-1]+(j<=i-1?C[i-1][j]:0);}
  unsigned char *bm[66]; for(int j=d;j<=k;j++){ bm[j]=calloc(C[n][j]/8+1,1); if(!bm[j]){printf("INVALID (memory)\n");return 1;} }
  long long cnt[66]={0}; u64 p[2]; long long lines=0,bad=0,over=0,topdup=0;
  u64 full=(n==64)?~0ULL:((1ULL<<n)-1);
  while(fread(p,8,2,stdin)==2){ u64 F=p[0],G=p[1]; lines++;
    if((F&~G)||(G&~full)||__builtin_popcountll(F)<d||__builtin_popcountll(G)!=k){bad++;continue;}
    u64 D=G&~F,t=D;
    while(1){ u64 S=F|t; int j=__builtin_popcountll(S); long long r=rank_(S);
      if(bm[j][r>>3]>>(r&7)&1){ if(j==k) topdup++; else over++; } else { bm[j][r>>3]|=1<<(r&7); cnt[j]++; }
      if(!t)break; t=(t-1)&D; } }
  int ok=!bad&&!over&&!topdup;
  for(int j=d;j<k;j++) if(cnt[j]!=C[n][j]) ok=0;
  printf("%s n %d d %d k %d intervals %lld (bad %lld, overlaps %lld, repeated tops %lld) levels:",ok?"VALID":"INVALID",n,d,k,lines,bad,over,topdup);
  for(int j=d;j<k;j++) printf(" %d:%lld/%lld",j,cnt[j],C[n][j]); printf(" tops used %lld of %lld\n",cnt[k],C[n][k]);
  return !ok; }
