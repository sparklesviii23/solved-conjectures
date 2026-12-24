// for HS(d,j): for each X in level s+1, count F in level s (hitting) with X\F = {u}, u unmatched closer of F (bracket mult j)
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64;
int r,w,j,d; u64 MASK;
int okset(u64 s){ if(!s) return 0; int first=-1,last=-1; for(int p=0;p<r;p++) if(s>>p&1){ if(first<0) first=p; else if(p-last>w) return 0; last=p; } return (r-last+first)<=w; }
u64 unmatched(u64 F){ int st=0; u64 cl=0; for(int t=0;t<2*r;t++){ int i=t%r; if(F>>i&1){ if(t<r) st+=j; } else if(st>0 && !(cl>>i&1)){ st--; cl|=1ULL<<i; } } return MASK&~F&~cl; }
int S; long hist[70];
void dfs(int p0,int last,int cnt,u64 m){
  if(cnt==S+1){ if(r-last+p0>w) return; // X in level S+1
    int c=0; for(int p=0;p<r;p++) if(m>>p&1){ u64 F=m&~(1ULL<<p); if(okset(F) && (unmatched(F)>>p&1)) c++; }
    hist[c]++; return; }
  for(int g=1;g<=w;g++){ int p=last+g; if(p>=r) break; dfs(p0,p,cnt+1,m|(1ULL<<p)); } }
int main(int argc,char**argv){ w=atoi(argv[1]); j=atoi(argv[2]); S=atoi(argv[3]); d=w+1; r=(j+1)*w+1; MASK=(r==64)?~0ULL:((1ULL<<r)-1);
  for(int p0=0;p0<w;p0++) dfs(p0,p0,1,1ULL<<p0);
  printf("w=%d j=%d level %d->%d: hist of #bracket-parents:",w,j,S,S+1); for(int c=0;c<10;c++) if(hist[c]) printf(" %d:%ld",c,hist[c]); printf("\n"); return 0; }
