// DLX (Knuth Algorithm X, dancing links) exact cover for symmetric bracket model of HS(w+1,1), r=2w+1 prime.
// primary items: orbit reps of hitting sets of size < d ; secondary items: orbit reps of tops (size d).
// usage: dlx w out  (out lines: "F G" hex orbit reps)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
typedef unsigned long long u64;
int r,w,d,j=1; u64 MASK;
static inline u64 rot(u64 x,int t){ t%=r; if(!t) return x; return ((x<<t)|(x>>(r-t)))&MASK; }
static inline u64 canon(u64 x){ u64 b=x; for(int t=1;t<r;t++){ u64 y=rot(x,t); if(y<b) b=y;} return b; }
int okset(u64 s){ if(!s) return 0; int first=-1,last=-1;
  for(int p=0;p<r;p++) if(s>>p&1){ if(first<0) first=p; else if(p-last>w) return 0; last=p; }
  return (r-last+first)<=w; }
u64 unmatched(u64 F){ int st=0; u64 cl=0;
  for(int t=0;t<2*r;t++){ int i=t%r; if(F>>i&1){ if(t<r) st+=j; } else if(st>0 && !(cl>>i&1)){ st--; cl|=1ULL<<i; } }
  return MASK&~F&~cl; }
u64 *HK; int *HV; size_t HS;
static inline size_t hh(u64 x){ x^=x>>33; x*=0xff51afd7ed558ccdULL; x^=x>>33; return x&(HS-1); }
int get(u64 x){ size_t i=hh(x); while(HK[i]){ if(HK[i]==x+1) return HV[i]; i=(i+1)&(HS-1);} return -1; }
void put(u64 x,int v){ size_t i=hh(x); while(HK[i]){ if(HK[i]==x+1){HV[i]=v;return;} i=(i+1)&(HS-1);} HK[i]=x+1; HV[i]=v; }
// DLX structures
int *L,*R,*U,*D,*C,*S,*ROW; int nnodes=0,cap;
int nprim, nitems;
int newnode(){ if(nnodes==cap){ cap*=2; L=realloc(L,cap*4);R=realloc(R,cap*4);U=realloc(U,cap*4);D=realloc(D,cap*4);C=realloc(C,cap*4);ROW=realloc(ROW,cap*4);} return nnodes++; }
void cover(int c){ L[R[c]]=L[c]; R[L[c]]=R[c]; for(int i=D[c];i!=c;i=D[i]) for(int k=R[i];k!=i;k=R[k]){ U[D[k]]=U[k]; D[U[k]]=D[k]; S[C[k]]--; } }
void uncover(int c){ for(int i=U[c];i!=c;i=U[i]) for(int k=L[i];k!=i;k=L[k]){ S[C[k]]++; U[D[k]]=k; D[U[k]]=k; } L[R[c]]=c; R[L[c]]=c; }
u64 *optF,*optV; int nopt=0,capopt=1024;
int *sol; long nodes=0; int root; int soldepth=-1; long nodelim=0;
int search(int depth){
  if(R[root]==root){ soldepth=depth; return 1; }
  if(nodelim && nodes>nodelim) return 0;
  nodes++; if((nodes&((1<<22)-1))==0) fprintf(stderr,"nodes=%ld depth=%d\n",nodes,depth);
  int c=-1,best=1<<30; for(int k=R[root];k!=root;k=R[k]){ if(S[k]<best){best=S[k];c=k; if(best==0) break;} }
  if(best==0) return 0;
  cover(c);
  for(int i=D[c];i!=c;i=D[i]){ sol[depth]=ROW[i];
    for(int k=R[i];k!=i;k=R[k]) cover(C[k]);
    if(search(depth+1)) return 1;
    for(int k=L[i];k!=i;k=L[k]) uncover(C[k]); }
  uncover(c); return 0; }
int main(int argc,char**argv){
  w=atoi(argv[1]); d=w+1; r=2*w+1; MASK=(1ULL<<r)-1; unsigned seed=argc>3?atoi(argv[3]):0; nodelim=argc>4?atol(argv[4]):0; srand(seed);
  HS=1<<24; HK=calloc(HS,8); HV=calloc(HS,4);
  int nrep=0; u64 *reps=malloc(8*(1<<22));
  for(u64 s=1;s<=MASK;s++){ int pc=__builtin_popcountll(s); if(pc>=d) continue; if(!okset(s)) continue; if(canon(s)!=s) continue; put(s,nrep); reps[nrep++]=s; }
  nprim=nrep;
  // tops registered lazily as secondary items, indices nrep.. ; first pass collect options
  optF=malloc(capopt*8); optV=malloc(capopt*8);
  int **mem=NULL; int *nmem=NULL; int capm=0; int ntop=0; int pos[64],c[64];
  for(int k=0;k<nrep;k++){ u64 F=reps[k]; int s=__builtin_popcountll(F); int e=d-s;
    u64 Uu=unmatched(F); int q=0; for(int p=0;p<r;p++) if(Uu>>p&1) pos[q++]=p; if(e>q) continue;
    for(int t=0;t<e;t++) c[t]=t;
    while(1){ u64 V=0; for(int t=0;t<e;t++) V|=1ULL<<pos[c[t]];
      int ids[4096],ni=0,bad=0; u64 sub=V;
      while(1){ int id; if(sub==V){ u64 T=canon(F|V); id=get(T); if(id<0){ id=nrep+ntop++; put(T,id);} } else id=get(canon(F|sub));
        for(int a=0;a<ni;a++) if(ids[a]==id) bad=1; ids[ni++]=id; if(!sub) break; sub=(sub-1)&V; }
      if(!bad){ if(nopt==capopt){capopt*=2; optF=realloc(optF,capopt*8); optV=realloc(optV,capopt*8);} 
        if(nopt>=capm){ capm=capm?2*capm:1024; mem=realloc(mem,capm*sizeof(int*)); nmem=realloc(nmem,capm*4);} 
        optF[nopt]=F; optV[nopt]=V; mem[nopt]=malloc(ni*4); memcpy(mem[nopt],ids,ni*4); nmem[nopt]=ni; nopt++; }
      int t=e-1; while(t>=0 && c[t]==q-e+t) t--; if(t<0) break; c[t]++; for(int u=t+1;u<e;u++) c[u]=c[u-1]+1; } }
  nitems=nrep+ntop; long tot=0; for(int o=0;o<nopt;o++) tot+=nmem[o];
  fprintf(stderr,"prim=%d sec=%d options=%d nodes=%ld\n",nprim,ntop,nopt,tot);
  cap=nitems+tot+16; L=malloc(cap*4);R=malloc(cap*4);U=malloc(cap*4);D=malloc(cap*4);C=malloc(cap*4);ROW=malloc(cap*4); S=calloc(nitems+1,4);
  // headers: node i = item i (0..nitems-1), root = nitems
  for(int i=0;i<=nitems;i++) newnode();
  root=nitems;
  // primary list: random order of linking to diversify ties
  int *perm=malloc(nprim*4); for(int i=0;i<nprim;i++) perm[i]=i; if(seed) for(int i=nprim-1;i>0;i--){ int k=rand()%(i+1); int t=perm[i]; perm[i]=perm[k]; perm[k]=t; }
  L[root]=root; R[root]=root;
  for(int a=0;a<nprim;a++){ int i=perm[a]; L[i]=L[root]; R[i]=root; R[L[root]]=i; L[root]=i; }
  for(int i=nprim;i<nitems;i++){ L[i]=i; R[i]=i; }
  for(int i=0;i<nitems;i++){ U[i]=i; D[i]=i; C[i]=i; }
  int *operm=malloc(nopt*4); for(int i=0;i<nopt;i++) operm[i]=i; if(seed) for(int i=nopt-1;i>0;i--){ int k=rand()%(i+1); int t=operm[i]; operm[i]=operm[k]; operm[k]=t; }
  for(int a=0;a<nopt;a++){ int o=operm[a]; int first=-1;
    for(int t=0;t<nmem[o];t++){ int it=mem[o][t]; int n=newnode(); C[n]=it; ROW[n]=o; S[it]++;
      U[n]=U[it]; D[n]=it; D[U[it]]=n; U[it]=n;
      if(first<0){ first=n; L[n]=n; R[n]=n; } else { L[n]=L[first]; R[n]=first; R[L[first]]=n; L[first]=n; } }
    free(mem[o]); }
  sol=malloc(nprim*4+16);
  clock_t t0=clock(); int ok=search(0);
  fprintf(stderr,"search %s nodes=%ld time=%.1fs\n",ok?"FOUND":"NONE",nodes,(double)(clock()-t0)/CLOCKS_PER_SEC);
  if(ok){ FILE *f=fopen(argv[2],"w"); for(int i=0;i<soldepth;i++){ int o=sol[i]; fprintf(f,"%llx %llx\n",optF[o],optF[o]|optV[o]); } fclose(f); }
  return ok?0:1; }
