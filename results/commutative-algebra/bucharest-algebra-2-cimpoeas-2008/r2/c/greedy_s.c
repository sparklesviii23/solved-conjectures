// streaming greedy bracket construction of an HS(d,j) partition, d=w+1, r=(j+1)w+1 <= 64.
// usage: greedy_s w j [hashlog]  -> writes "F G" hex lines to stdout; summary to stderr.
// Bottoms are processed level by level (sizes j+2..w) in depth-first order of their gap sequences.
// Covered sets are kept in a colex-rank bitmap (sizes <= d) when it fits in 1 GB, else bitmap for sizes < d
// plus a hash set for tops.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
int r,w,j,d; u64 MASK;
u64 Cb[65][66]; u64 off[66]; unsigned char *BM; int bm_top; // bm_top: 1 if tops in bitmap
u64 *H; size_t HS, hn=0;
static inline size_t hh(u64 x){ x^=x>>33; x*=0xff51afd7ed558ccdULL; x^=x>>33; x*=0xc4ceb9fe1a85ec53ULL; x^=x>>33; return x&(HS-1); }
static inline u64 crank(u64 m){ u64 rk=0; int i=1; while(m){ int p=__builtin_ctzll(m); rk+=Cb[p][i]; i++; m&=m-1; } return rk; }
static inline int has(u64 m){ int s=__builtin_popcountll(m);
  if(s<d || bm_top){ u64 b=off[s]+crank(m); return (BM[b>>3]>>(b&7))&1; }
  size_t i=hh(m); while(H[i]){ if(H[i]==m+1) return 1; i=(i+1)&(HS-1);} return 0; }
static inline void ins(u64 m){ int s=__builtin_popcountll(m);
  if(s<d || bm_top){ u64 b=off[s]+crank(m); BM[b>>3]|=1<<(b&7); return; }
  size_t i=hh(m); while(H[i]){ if(H[i]==m+1) return; i=(i+1)&(HS-1);} H[i]=m+1; hn++;
  if(hn*4>HS*3){ fprintf(stderr,"hash too full\n"); exit(2);} }
u64 unmatched(u64 F){ int st=0; u64 cl=0;
  for(int t=0;t<2*r;t++){ int i=t%r; if(F>>i&1){ if(t<r) st+=j; } else if(st>0 && !(cl>>i&1)){ st--; cl|=1ULL<<i; } }
  return MASK&~F&~cl; }
long nint=0, fallback=0; int curS;
int try_set(u64 F,u64 C,int e,u64 *best){ int pos[64],c[64],q=0; for(int p=0;p<r;p++) if(C>>p&1) pos[q++]=p; if(e>q) return 0;
  for(int k=0;k<e;k++) c[k]=k;
  while(1){ u64 V=0; for(int k=0;k<e;k++) V|=1ULL<<pos[c[k]];
    int ok=1; u64 sub=V; while(1){ if(has(F|sub)){ok=0;break;} if(!sub) break; sub=(sub-1)&V; }
    if(ok){ *best=V; return 1; }
    int k=e-1; while(k>=0 && c[k]==q-e+k) k--; if(k<0) return 0; c[k]++; for(int t=k+1;t<e;t++) c[t]=c[t-1]+1; } }
void process(u64 F){
  if(has(F)) return; int e=d-curS; u64 V;
  if(!try_set(F,unmatched(F),e,&V)){ if(!try_set(F,MASK&~F,e,&V)){ printf("FAIL\n"); fprintf(stderr,"FAIL r=%d d=%d level %d after %ld intervals\n",r,d,curS,nint); exit(1);} fallback++; }
  u64 sub=V; while(1){ ins(F|sub); if(!sub) break; sub=(sub-1)&V; }
  printf("%llx %llx\n",F,F|V); nint++; }
void dfs(int p0,int last,int cnt,u64 m){
  if(cnt==curS){ if(r-last+p0<=w) process(m); return; }
  for(int g=1;g<=w;g++){ int p=last+g; if(p>=r) break; dfs(p0,p,cnt+1,m|(1ULL<<p)); } }
int main(int argc,char**argv){
  w=atoi(argv[1]); j=atoi(argv[2]); d=w+1; r=(j+1)*w+1; MASK=(r==64)?~0ULL:((1ULL<<r)-1);
  int hl=argc>3?atoi(argv[3]):26;
  for(int n=0;n<=64;n++){ Cb[n][0]=1; for(int k=1;k<=65;k++) Cb[n][k]= n==0?0: Cb[n-1][k-1]+Cb[n-1][k]; }
  // Cb[n][k] = C(n,k) for n<=64 (computed by Pascal, rows n-1 needed; fix row 0)
  for(int k=1;k<=65;k++) Cb[0][k]=0;
  for(int n=1;n<=64;n++) for(int k=1;k<=65;k++) Cb[n][k]=Cb[n-1][k-1]+Cb[n-1][k];
  u64 tot=0; for(int s=0;s<=d;s++){ off[s]=tot; tot+= Cb[r][s]; }
  u64 totlow=off[d];
  if(tot/8 <= (1ULL<<30)){ bm_top=1; BM=calloc(tot/8+1,1); }
  else { bm_top=0; if(totlow/8 > (3ULL<<29)){ fprintf(stderr,"bitmap too big\n"); return 3;} BM=calloc(totlow/8+1,1); HS=1ULL<<hl; H=calloc(HS,8); }
  if(!BM){ fprintf(stderr,"alloc\n"); return 3; }
  fprintf(stderr,"r=%d d=%d j=%d bitmap=%llu MB tops_in_bitmap=%d\n",r,d,j,(unsigned long long)((bm_top?tot:totlow)/8>>20),bm_top);
  for(curS=j+2;curS<=w;curS++) for(int p0=0;p0<w;p0++) dfs(p0,p0,1,1ULL<<p0);
  fprintf(stderr,"DONE r=%d d=%d j=%d intervals=%ld fallback=%ld\n",r,d,j,nint,fallback);
  return 0; }
