/* Encoding A31-sym: as gen.c (tops exactly k, chained x/b variables), but only partitions invariant under the
   reflection s(i) = -i mod n (0-based vertex labels) are searched: the interval of the top s(G) is s([F,G]).
   Variables exist for one top per s-orbit; x[s G, s H] is the same variable as x[G,H]. Coverage (exactly one) is
   imposed for one face per s-orbit; a literal occurring twice in a coverage list is forced false (two distinct
   intervals [F,G], s[F,G] would both contain the s-fixed face). Self-symmetric tops get b[G,v] = b[G,s v].
   A SAT answer gives an (invariant) partition, checked afterwards by check.c / check2.py without symmetry.
   UNSAT here says nothing about non-invariant partitions.
   Usage: gensym n m k out.cnf out.map   (map: "G firstvar_of_rep_b  rep_G" per top; decode with decsym.py) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static int n,m,k; static uint32_t full;
static uint32_t rot(uint32_t x,int r){ r%=n; if(!r) return x; return ((x<<r)|(x>>(n-r)))&full; }
static int isface(uint32_t x){ uint32_t a=x; for(int i=1;i<m;i++) a&=rot(x,i); return a==0; }
static uint32_t sg(uint32_t x){ uint32_t y=0; for(int i=0;i<n;i++) if(x>>i&1) y|=1u<<((n-i)%n); return y; }
static uint32_t ext(uint32_t H,uint32_t G){ uint32_t r=0; int j=0; for(int i=0;i<n;i++) if(G>>i&1){ if(H>>i&1) r|=1u<<j; j++; } return r; }
static uint32_t dep(uint32_t l,uint32_t G){ uint32_t r=0; int j=0; for(int i=0;i<n;i++) if(G>>i&1){ if(l>>j&1) r|=1u<<i; j++; } return r; }
static FILE*out; static long ncl=0,nv=0;
static void c1(long a){fprintf(out,"%ld 0\n",a);ncl++;} static void c2(long a,long b){fprintf(out,"%ld %ld 0\n",a,b);ncl++;}
static void c3(long a,long b,long c){fprintf(out,"%ld %ld %ld 0\n",a,b,c);ncl++;}
static uint32_t *tops; static int ntops; static int *idx; static long *base; static int *rep;
static long xvar(int t,uint32_t H){ uint32_t G=tops[t]; if(rep[t]==t) return base[t]+k+ext(H,G); int r=rep[t]; return base[r]+k+ext(sg(H),tops[r]); }
static int cmpl(const void*a,const void*b){ long x=*(long*)a,y=*(long*)b; return x<y?-1:x>y; }
int main(int argc,char**argv){
  n=atoi(argv[1]); m=atoi(argv[2]); k=atoi(argv[3]); full=(1u<<n)-1; uint32_t N=1u<<n;
  tops=malloc(4*2000000); idx=malloc(4*(size_t)N); memset(idx,-1,4*(size_t)N); ntops=0;
  for(uint32_t x=0;x<N;x++) if(__builtin_popcount(x)==k&&isface(x)){ idx[x]=ntops; tops[ntops++]=x; }
  base=malloc(8*ntops); rep=malloc(4*ntops); long L=1L<<k;
  for(int t=0;t<ntops;t++){ int s=idx[sg(tops[t])]; rep[t]= s<t? s : t; }
  for(int t=0;t<ntops;t++) if(rep[t]==t){ base[t]=nv+1; nv+=k+L; }
  /* face -> list of tops containing it (only for orbit-representative faces H <= sg(H)) */
  int *cnt=calloc(N,4);
  for(int t=0;t<ntops;t++) for(long l=0;l<L;l++){ uint32_t H=dep(l,tops[t]); if(H<=sg(H)) cnt[H]++; }
  long *off=malloc(8*((size_t)N+1)); off[0]=0; for(uint32_t x=0;x<N;x++) off[x+1]=off[x]+cnt[x];
  long *lst=malloc(8*off[N]); memset(cnt,0,4*(size_t)N);
  for(int t=0;t<ntops;t++) for(long l=0;l<L;l++){ uint32_t H=dep(l,tops[t]); if(H<=sg(H)) lst[off[H]+cnt[H]++]=xvar(t,H); }
  out=fopen(argv[4],"w"); fprintf(out,"p cnf %20d %20d\n",0,0);
  for(int t=0;t<ntops;t++){ if(rep[t]!=t) continue; uint32_t G=tops[t]; long b0=base[t];
    for(long l=0;l<L;l++){ long xv=b0+k+l; if(l==L-1){ c1(xv); continue; }
      int w=63-__builtin_clzll((unsigned long long)(~l&(L-1))); long up=b0+k+(l|(1L<<w)), bw=b0+w;
      c2(-xv,up); c2(-xv,-bw); c3(xv,-up,bw); }
    if(sg(G)==G){ for(int j=0;j<k;j++){ uint32_t v=dep(1u<<j,G); int j2=__builtin_ctz(ext(sg(v),G)); if(j2>j){ c2(-(b0+j),b0+j2); c2(b0+j,-(b0+j2)); } } }
  }
  for(uint32_t H=0;H<N;H++){ long a=off[H],c=off[H+1]-a; if(!(H<=sg(H))) continue;
    if(c==0){ if(__builtin_popcount(H)<=k&&isface(H)){ fprintf(out,"0\n"); ncl++; } continue; }
    qsort(lst+a,c,8,cmpl); long u=0;
    for(long i=0;i<c;i++){ if(i+1<c&&lst[a+i]==lst[a+i+1]){ c1(-lst[a+i]); while(i+1<c&&lst[a+i]==lst[a+i+1]) i++; continue; } lst[a+u++]=lst[a+i]; }
    c=u; if(c==0){ fprintf(out,"0\n"); ncl++; continue; }
    for(long i=0;i<c;i++) fprintf(out,"%ld ",lst[a+i]); fprintf(out,"0\n"); ncl++;
    if(c<=5){ for(long i=0;i<c;i++) for(long j=i+1;j<c;j++) c2(-lst[a+i],-lst[a+j]); }
    else { long s0=nv+1; nv+=c-1; for(long i=0;i<c;i++){ long xi=lst[a+i];
      if(i<c-1) c2(-xi,s0+i); if(i>0){ c2(-xi,-(s0+i-1)); if(i<c-1) c2(-(s0+i-1),s0+i); } } }
  }
  fseek(out,0,SEEK_SET); fprintf(out,"p cnf %20ld %20ld",nv,ncl); fclose(out);
  FILE*mp=fopen(argv[5],"w"); for(int t=0;t<ntops;t++) fprintf(mp,"%u %ld %u\n",tops[t],base[rep[t]],tops[rep[t]]); fclose(mp);
  fprintf(stderr,"sym n=%d m=%d k=%d tops=%d vars=%ld clauses=%ld\n",n,m,k,ntops,nv,ncl); return 0; }
