// symmetric (rotation, r prime) bracket-restricted SAT model for HS(w+1,1), r=2w+1.
// usage: symj1 w cnf_out map_out   -> writes DIMACS and variable map (F V hex per var)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
int r,w,d,j=1,filt=0,mode=0,K3=99,K4=99; u64 MASK;
static inline u64 rot(u64 x,int t){ t%=r; if(!t) return x; return ((x<<t)|(x>>(r-t)))&MASK; }
static inline u64 canon(u64 x){ u64 b=x; for(int t=1;t<r;t++){ u64 y=rot(x,t); if(y<b) b=y;} return b; }
int ins_ok(u64 s){ // all cyclic gaps <= w
  if(!s) return 0; int first=-1,last=-1;
  for(int p=0;p<r;p++) if(s>>p&1){ if(first<0) first=p; else if(p-last>w) return 0; last=p; }
  return (r-last+first)<=w; }
u64 unmatched(u64 F){ int st=0; u64 cl=0;
  for(int t=0;t<2*r;t++){ int i=t%r; if(F>>i&1){ if(t<r) st+=j; } else if(st>0 && !(cl>>i&1)){ st--; cl|=1ULL<<i; } }
  return MASK&~F&~cl; }
// hash map canonical small set -> index
u64 *HK; int *HV; size_t HS;
static inline size_t hh(u64 x){ x^=x>>33; x*=0xff51afd7ed558ccdULL; x^=x>>33; return x&(HS-1); }
int get(u64 x){ size_t i=hh(x); while(HK[i]){ if(HK[i]==x+1) return HV[i]; i=(i+1)&(HS-1);} return -1; }
void put(u64 x,int v){ size_t i=hh(x); while(HK[i]){ if(HK[i]==x+1){HV[i]=v;return;} i=(i+1)&(HS-1);} HK[i]=x+1; HV[i]=v; }
int main(int argc,char**argv){
  w=atoi(argv[1]); filt=argc>4?atoi(argv[4]):0; mode=argc>5?atoi(argv[5]):0; K3=argc>6?atoi(argv[6]):99; K4=argc>7?atoi(argv[7]):99; d=w+1; r=2*w+1; MASK=(1ULL<<r)-1;
  HS=1<<24; HK=calloc(HS,8); HV=calloc(HS,4);
  int nrep=0; u64 *reps=malloc(8*(1<<22));
  for(u64 s=1;s<=MASK;s++){ int pc=__builtin_popcountll(s); if(pc>=d) continue; if(!ins_ok(s)) continue;
    if(canon(s)!=s) continue; put(s,nrep); reps[nrep++]=s; }
  fprintf(stderr,"reps=%d\n",nrep);
  // incidence lists: per rep dynamic arrays of (var, mult)
  int minlev=getenv("MINLEV")?atoi(getenv("MINLEV")):0, maxlev=getenv("MAXLEV")?atoi(getenv("MAXLEV")):99, alomax=getenv("ALOMAX")?atoi(getenv("ALOMAX")):99;
  // fixed intervals: orbit reps; mark covered canonical members (small reps and tops)
  char *fixcov=calloc(nrep,1); u64 *fixtops=NULL; int nfixt=0;
  if(getenv("FIXED")){ FILE *ff=fopen(getenv("FIXED"),"r"); u64 a,b; int nf=0;
    while(fscanf(ff,"%llx %llx",&a,&b)==2){ u64 V=b&~a, sub=V; nf++;
      while(1){ if(sub!=V){ int id=get(canon(a|sub)); if(id<0||fixcov[id]){ fprintf(stderr,"bad fixed\n"); exit(1);} fixcov[id]=1; }
        if(!sub) break; sub=(sub-1)&V; }
      fixtops=realloc(fixtops,(nfixt+1)*8); fixtops[nfixt++]=canon(b); }
    fclose(ff); fprintf(stderr,"fixed intervals=%d\n",nf); }
  int caprep=nrep*40+1000000, ntop=0; int **inc=calloc(caprep,sizeof(int*)); int *ninc=calloc(caprep,4), *cinc=calloc(caprep,4);
  FILE *fm=fopen(argv[3],"w"); int nv=0; long ninc_tot=0; int *forced=NULL; int nforced=0, cf=0;
  int pos[64], c[64];
  for(int k=0;k<nrep;k++){ u64 F=reps[k]; int s=__builtin_popcountll(F); int e=d-s; if(s<minlev||s>maxlev||fixcov[k]) continue;
    u64 U=unmatched(F); int q=0; for(int p=0;p<r;p++) if(U>>p&1) pos[q++]=p; if(e>q) continue;
    for(int t=0;t<e;t++) c[t]=t;
    // required closers: unmatched u_k whose preceding arc has a nonempty Dyck word (filter mode)
    u64 REQ=0; if(filt){ for(int k=0;k<q;k++){ int a=pos[(k+q-1)%q], b=pos[k]; if(((a+1)%r)!=b) REQ|=1ULL<<b; } }
    while(1){ u64 V=0; for(int t=0;t<e;t++) V|=1ULL<<pos[c[t]];
      int rej=0;
      if(filt && s<=filt){ int in[64]; for(int k=0;k<q;k++) in[k]=(V>>pos[k])&1;
        if(mode==1){ for(int k=0;k<q;k++) if(!in[k]&&!in[(k+1)%q]) rej=1; }
        else if(mode==2){ for(int k=0;k<q;k++) if(in[k]&&in[(k+1)%q]&&in[(k+2)%q]) rej=1; }
        else if(mode==3){ int run=0,mx=0; for(int k=0;k<2*q;k++){ if(in[k%q]) {run++; if(run>mx) mx=run;} else run=0; } if(mx>2) rej=1; for(int k=0;k<q;k++) if(!in[k]&&!in[(k+1)%q]&&!in[(k+2)%q]) rej=1; }
        else if(mode==5){ int K=(s==3)?K3:K4; if(s<=4){ int run=0; for(int k=0;k<2*q;k++){ if(in[k%q]){ run++; if(run>=K) rej=1; } else run=0; } } }
        else if(mode==0){ if((V&REQ)!=REQ) rej=1; } }
      if(rej){ int t=e-1; while(t>=0 && c[t]==q-e+t) t--; if(t<0) break; c[t]++; for(int u=t+1;u<e;u++) c[u]=c[u-1]+1; continue; }
      nv++; fprintf(fm,"%llx %llx\n",F,V);
      // members of size < d: F|V' for V' proper subset of V
      int bad=0; int idxs[1<<12]; int ni=0;
      u64 sub=V; while(1){ if(sub!=V){ int id=get(canon(F|sub)); // must exist
            for(int a=0;a<ni;a++) if(idxs[a]==id){bad=1;} idxs[ni++]=id; }
          if(!sub) break; sub=(sub-1)&V; }
      { u64 T=canon(F|V); int id=get(T); if(id<0){ id=nrep+ntop; put(T,id); ntop++; if(nrep+ntop>=caprep){ fprintf(stderr,"cap\n"); exit(1);} }
        for(int a=0;a<ni;a++) if(idxs[a]==id) bad=1; idxs[ni++]=id; }
      { u64 sub2=V; while(1){ if(sub2!=V){ int id=get(canon(F|sub2)); if(id>=0 && id<nrep && fixcov[id]) bad=1; } else { u64 T=canon(F|V); for(int a=0;a<nfixt;a++) if(fixtops[a]==T) bad=1; } if(!sub2) break; sub2=(sub2-1)&V; } }
      if(bad){ if(nforced==cf){cf=cf?2*cf:1024; forced=realloc(forced,cf*4);} forced[nforced++]=nv; }
      else for(int a=0;a<ni;a++){ int id=idxs[a]; if(ninc[id]==cinc[id]){cinc[id]=cinc[id]?2*cinc[id]:8; inc[id]=realloc(inc[id],cinc[id]*4);} inc[id][ninc[id]++]=nv; ninc_tot++; }
      int t=e-1; while(t>=0 && c[t]==q-e+t) t--; if(t<0) break; c[t]++; for(int u=t+1;u<e;u++) c[u]=c[u-1]+1; }
  }
  fclose(fm);
  fprintf(stderr,"vars=%d incidences=%ld forced_false=%d tops=%d\n",nv,ninc_tot,nforced,ntop);
  // count clauses: per rep: 1 ALO + seq counter AMO 3n-4 (n>=2) ; aux vars n-1
  long ncl=nforced, naux=0;
  for(int k=0;k<nrep+ntop;k++){ int n=ninc[k]; if(k<nrep && !fixcov[k] && __builtin_popcountll(reps[k])<=alomax){ if(n==0){ printf("NOCAND rep %llx\n",reps[k]); return 1;} ncl+=1;} if(n>=2){ ncl+=3*(long)n-4; naux+=n-1; } }
  FILE *fc=fopen(argv[2],"w"); fprintf(fc,"p cnf %ld %ld\n",(long)nv+naux,ncl);
  for(int a=0;a<nforced;a++) fprintf(fc,"-%d 0\n",forced[a]);
  long aux=nv;
  for(int k=0;k<nrep+ntop;k++){ int n=ninc[k]; int *x=inc[k];
    if(k<nrep && !fixcov[k] && __builtin_popcountll(reps[k])<=alomax){ for(int a=0;a<n;a++) fprintf(fc,"%d ",x[a]); fprintf(fc,"0\n"); }
    if(n>=2){ long s0=aux+1; aux+=n-1; // s_i = s0+i, i=0..n-2
      fprintf(fc,"-%d %ld 0\n",x[0],s0);
      for(int i=1;i<n-1;i++){ fprintf(fc,"-%d %ld 0\n-%ld %ld 0\n-%d -%ld 0\n",x[i],s0+i,s0+i-1,s0+i,x[i],s0+i-1); }
      fprintf(fc,"-%d -%ld 0\n",x[n-1],s0+n-2); } }
  fclose(fc); fprintf(stderr,"clauses=%ld\n",ncl); return 0; }
