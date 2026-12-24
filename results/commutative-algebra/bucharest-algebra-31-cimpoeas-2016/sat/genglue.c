/* Gluing search (Lemma G of result.md). Path P = 1-2-...-N (bit i = vertex i+1), faces: no m consecutive.
   For a face G: r(G) = suffix run (vertices N, N-1, ...), u(G) = prefix run (1, 2, ...), q = r+u (each <= m-1).
   We look for an interval partition of the whole complex Ind_m(P_N) such that every interval [F,G] satisfies
      |G| + m - 1 >= t                      if q <= m-1,
      |G| + gam(q) >= t, gam(m) = m-2, gam(q >= m+1) = m-3,   or
      (F contains both runs of G and |G| + m - 1 >= t)          if q >= m.
   Then (Lemma G) D(N+m+1, m) has an interval partition with all tops >= t.
   Variables per admissible top G: y_G (G is a top), b[G,v] (v in F), x[G,H] (H in [F,G]):
      x[G,H] <-> x[G,H+w] & !b[G,w] (w = highest local bit missing from H), x[G,G] <-> y_G.
   Each face H: exactly one admissible G with x[G,H].  If only the run-containing bottom is admissible: b[G,v] = 1 on runs.
   With a 6th argument (tau table from tau.py) the exact local values are used instead (Lemma G'):
      admissible iff |G| - q + tau(r,u,F cap runs) >= t; disallowed run patterns of F are excluded by clauses.
   Usage: genglue N m t out.cnf out.map [tau.txt [b]]   (b = block length of the tau table, default m+1)  (map lines: "G firstvar k"; y = firstvar, b = firstvar+1.., x = firstvar+1+k+loc) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static int N, m, t;
static int isface(uint32_t x){ uint32_t a=x; for(int i=1;i<m;i++) a&=x>>i; return a==0; }
static uint32_t dep(uint32_t loc, uint32_t G){ uint32_t r=0; int j=0; for(int i=0;i<N;i++) if(G>>i&1){ if(loc>>j&1) r|=1u<<i; j++; } return r; }
static int tauv[16][16][1<<14]; static int havetau=0; static int bl;
static FILE*out; static long ncl=0, nv=0;
static void C(int n_, int*l){ for(int i=0;i<n_;i++) fprintf(out,"%d ",l[i]); fprintf(out,"0\n"); ncl++; }
static void c1(int a){int l[1]={a};C(1,l);} static void c2(int a,int b){int l[2]={a,b};C(2,l);} static void c3(int a,int b,int c){int l[3]={a,b,c};C(3,l);}
int main(int argc,char**argv){
  N=atoi(argv[1]); m=atoi(argv[2]); t=atoi(argv[3]); uint32_t NN=1u<<N;
  bl = argc>7 ? atoi(argv[7]) : m+1;
  if(argc>6){ havetau=1; FILE*tf=fopen(argv[6],"r"); char buf[1<<20]; while(fgets(buf,sizeof buf,tf)){ int r,u,F,v; if(sscanf(buf,"%d %d %d %d",&r,&u,&F,&v)==4){ /* compress seg mask to run-only index */
      int idx=(F&((1<<r)-1)) | (((F>>(r+bl))&((1<<u)-1))<<r); tauv[r][u][idx]=v; } } fclose(tf); }
  int ntops=0; uint32_t *tops=malloc(4*NN); int *mode=malloc(4*NN); long *base=malloc(8*NN);
  for(uint32_t G=0;G<NN;G++){ if(!isface(G)) continue; int k=__builtin_popcount(G);
    int r=0; while(r<m-1 && (G>>(N-1-r)&1)) r++; int u=0; while(u<m-1 && (G>>u&1)) u++;
    int q=r+u, md=-1;
    if(havetau){ int all=1, any=0; for(int p=0;p<(1<<q);p++){ if(k-q+tauv[r][u][p]>=t) any=1; else all=0; }
      if(any){ tops[ntops]=G; mode[ntops]=all?0:2; ntops++; } continue; }
    if(q<=m-1){ if(k+m-1>=t) md=0; }
    else { int gam=(q==m)?m-2:m-3; if(k+gam>=t) md=0; else if(k+m-1>=t) md=1; }
    if(md>=0){ tops[ntops]=G; mode[ntops]=md; ntops++; } }
  int *cnt=calloc(NN,4);
  for(int i=0;i<ntops;i++){ long L=1L<<__builtin_popcount(tops[i]); for(long l=0;l<L;l++) cnt[dep(l,tops[i])]++; }
  long *off=malloc(8*(NN+1)); off[0]=0; for(uint32_t x=0;x<NN;x++) off[x+1]=off[x]+cnt[x];
  int *lst=malloc(4*off[NN]); memset(cnt,0,4*NN);
  out=fopen(argv[4],"w"); fprintf(out,"p cnf %20d %20d\n",0,0);
  for(int i=0;i<ntops;i++){ uint32_t G=tops[i]; int k=__builtin_popcount(G); long L=1L<<k; base[i]=nv+1; nv+=1+k+L;
    int y=(int)base[i];
    for(long l=0;l<L;l++){ int xv=(int)(base[i]+1+k+l); uint32_t H=dep(l,G); lst[off[H]+cnt[H]++]=xv;
      if(l==L-1){ c2(-xv,y); c2(xv,-y); continue; }
      int w=63-__builtin_clzll((unsigned long long)(~l&(L-1)));
      int up=(int)(base[i]+1+k+(l|(1L<<w))), bw=(int)(base[i]+1+w);
      c2(-xv,up); c2(-xv,-bw); c3(xv,-up,bw); }
    if(mode[i]==2){ int r=0; while(r<m-1 && (G>>(N-1-r)&1)) r++; int u=0; while(u<m-1 && (G>>u&1)) u++; int q=r+u;
      /* local index of run vertices: pattern bit j<r <-> path bit N-r+j ; bit r+j <-> path bit j */
      int lj[32]; int j=0; for(int v=0;v<N;v++) if(G>>v&1){ lj[v]=j; j++; }
      for(int p=0;p<(1<<q);p++){ if(k-q+tauv[r][u][p]>=t) continue; int cl[32], nc=0;
        for(int b=0;b<q;b++){ int v = b<r ? N-r+b : b-r; int bv=(int)(base[i]+1+lj[v]); cl[nc++] = (p>>b&1) ? -bv : bv; }
        cl[nc++]=-y; C(nc,cl); } }
    if(mode[i]==1){ int r=0; while(r<m-1 && (G>>(N-1-r)&1)) r++; int u=0; while(u<m-1 && (G>>u&1)) u++;
      int j=0; for(int v=0;v<N;v++) if(G>>v&1){ if(v<u || v>=N-r) c1((int)(base[i]+1+j)); j++; } }
  }
  long nf=0;
  for(uint32_t H=0;H<NN;H++){ if(!isface(H)) continue; nf++; long a=off[H], c=off[H+1]-a;
    if(c==0){ fprintf(out,"0\n"); ncl++; fprintf(stderr,"face %u has no admissible top\n",H); continue; }
    for(long i=0;i<c;i++) fprintf(out,"%d ",lst[a+i]); fprintf(out,"0\n"); ncl++;
    if(c<=5){ for(long i=0;i<c;i++) for(long j=i+1;j<c;j++) c2(-lst[a+i],-lst[a+j]); }
    else { long s0=nv+1; nv+=c-1; for(long i=0;i<c;i++){ int xi=lst[a+i];
      if(i<c-1) c2(-xi,(int)(s0+i)); if(i>0){ c2(-xi,-(int)(s0+i-1)); if(i<c-1) c2(-(int)(s0+i-1),(int)(s0+i)); } } }
  }
  fseek(out,0,SEEK_SET); fprintf(out,"p cnf %20ld %20ld",nv,ncl); fclose(out);
  FILE*mp=fopen(argv[5],"w"); for(int i=0;i<ntops;i++) fprintf(mp,"%u %ld %d\n",tops[i],base[i],__builtin_popcount(tops[i])); fclose(mp);
  fprintf(stderr,"N=%d m=%d t=%d admissible tops=%d faces=%ld vars=%ld clauses=%ld\n",N,m,t,ntops,nf,nv,ncl);
  return 0; }
