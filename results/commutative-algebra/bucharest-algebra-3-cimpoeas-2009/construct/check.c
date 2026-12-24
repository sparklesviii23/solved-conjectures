/* check: reads "F G" lines (decimal u64 bitmasks) from stdin; verifies they partition
   {S subset [n] : d <= |S| <= k} into intervals [F,G] with |F| >= d, F subset G, |G| = k (truncated form).
   Independent of the generators: marks each covered set in a per-level bitmap indexed by colex rank.
   usage: check n d k < partition */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64;
static long long C[66][66]; static int n,d,k;
static long rk(u64 S){ long r=0; int i=0; for(int b=0;b<n;b++) if(S>>b&1){ r+=C[b][i+1]; i++; } return r; }
int main(int argc,char**argv){ n=atoi(argv[1]); d=atoi(argv[2]); k=atoi(argv[3]);
  for(int i=0;i<66;i++){C[i][0]=1; for(int j=1;j<=i;j++) C[i][j]=C[i-1][j-1]+(j<=i-1?C[i-1][j]:0);}
  unsigned char *bm[66]; for(int j=d;j<=k;j++) bm[j]=calloc(C[n][j]/8+1,1);
  u64 F,G; long lines=0, bad=0, over=0, cov=0;
  u64 full = (n==64)? ~0ULL : ((1ULL<<n)-1);
  while(scanf("%llu %llu",&F,&G)==2){ lines++;
    if((F&~G) || (G&~full) || __builtin_popcountll(F)<d || __builtin_popcountll(G)!=k){ bad++; continue; }
    u64 D=G&~F, t=D; while(1){ u64 S=F|t; int j=__builtin_popcountll(S); long r=rk(S);
      if(bm[j][r>>3]>>(r&7)&1) over++; else { bm[j][r>>3]|=1<<(r&7); cov++; }
      if(!t) break; t=(t-1)&D; } }
  long total=0; for(int j=d;j<=k;j++) total+=C[n][j];
  int ok = !bad && !over && cov==total;
  printf("%s n %d d %d k %d intervals %ld sets %ld of %ld (bad %ld, overlaps %ld)\n", ok?"VALID":"INVALID", n,d,k,lines,cov,total,bad,over);
  return !ok; }
