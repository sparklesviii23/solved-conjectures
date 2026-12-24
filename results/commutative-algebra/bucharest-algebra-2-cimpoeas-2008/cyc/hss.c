// hss r d step maxgaps map : HS SAT model with symmetry under the rotations by multiples of `step`
// (group of order r/gcd(r,step)); one variable per orbit of intervals [F,G] (|G| = d, F hitting, F ⊆ G,
// G\F inside at most `maxgaps` gaps of F); constraints per orbit representative of hitting sets of size <= d:
// size < d: exactly one interval contains it; size d: at most one.  Map file: one "F G" (hex) per variable.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
int r,d,w,step,maxg; u64 MASK;
static inline u64 rot(u64 s,int t){ t%=r; if(!t) return s; return ((s<<t)|(s>>(r-t)))&MASK; }
int ord; int *stI; long capv=1<<20;
u64 canon(u64 s){ u64 b=s; for(int i=1;i<ord;i++){ u64 x=rot(s,i*step); if(x<b) b=x; } return b; }
int hits(u64 s){ for(int t=0;t<r;t++){ int ok=0; for(int q=0;q<w;q++) if(s>>((t+q)%r)&1){ok=1;break;} if(!ok) return 0;} return 1; }
int ngaps(u64 F,u64 X){ int start=__builtin_ctzll(F); int cnt=0,inx=0; for(int c=1;c<=r;c++){ int q=(start+c)%r; if(F>>q&1){ if(inx) cnt++; inx=0; } else if(X>>q&1) inx=1; } return cnt; }
// hash map u64 -> int index
typedef struct { u64 *k; int *v; size_t cap; } HM;
void hm_init(HM*h,size_t cap){ h->cap=1; while(h->cap<cap*2) h->cap<<=1; h->k=calloc(h->cap,8); h->v=malloc(h->cap*sizeof(int)); }
static inline size_t hf(u64 x,size_t cap){ x^=x>>33; x*=0xff51afd7ed558ccdULL; x^=x>>33; return x&(cap-1); }
int hm_get(HM*h,u64 key){ size_t i=hf(key,h->cap); while(h->k[i]){ if(h->k[i]==key+1) return h->v[i]; i=(i+1)&(h->cap-1);} return -1; }
void hm_put(HM*h,u64 key,int val){ size_t i=hf(key,h->cap); while(h->k[i]){ if(h->k[i]==key+1){h->v[i]=val;return;} i=(i+1)&(h->cap-1);} h->k[i]=key+1; h->v[i]=val; }
u64 *reps; int nr=0, capr=1<<16;
void rec(int pos,int cnt,u64 s){ if(cnt>d) return;
  if(pos>=w){ int z=1; for(int q=1;q<=w;q++) if(s>>(pos-q)&1){z=0;break;} if(z) return; }
  if(pos==r){ if(hits(s) && canon(s)==s){ if(nr==capr){capr*=2; reps=realloc(reps,capr*8);} reps[nr++]=s; } return; }
  rec(pos+1,cnt,s); rec(pos+1,cnt+1,s|(1ULL<<pos)); }
int gcd(int a,int b){ while(b){int t=a%b;a=b;b=t;} return a; }
int main(int argc,char**argv){ r=atoi(argv[1]); d=atoi(argv[2]); step=atoi(argv[3]); maxg=atoi(argv[4]); w=d-1;
  MASK=(r==64)?~0ULL:((1ULL<<r)-1); ord=r/gcd(r,step); reps=malloc(capr*8); stI=malloc(capv*sizeof(int));
  rec(0,0,0); HM H; hm_init(&H,nr); for(int i=0;i<nr;i++) hm_put(&H,reps[i],i);
  int **lst=calloc(nr,sizeof(int*)); int *ln=calloc(nr,sizeof(int)),*lc=calloc(nr,sizeof(int));
  FILE *mp=fopen(argv[5],"w"); long nv=0; int pos[64]; 
  // we enumerate intervals with F = an orbit representative; every interval orbit has such a member
  // (if the stabiliser of F is nontrivial, several (F,G) in the same orbit are generated: dedupe by canonical G among them)
  for(int i=0;i<nr;i++){ u64 F=reps[i]; int f=__builtin_popcountll(F), need=d-f, m=0;
    for(int t=0;t<r;t++) if(!(F>>t&1)) pos[m++]=t;
    // stabiliser rotations of F
    int stab[64],ns=0; for(int a=0;a<ord;a++) if(rot(F,a*step)==F) stab[ns++]=a;
    int c[64]; for(int q=0;q<need;q++) c[q]=q;
    while(1){ u64 G=F; for(int q=0;q<need;q++) G|=1ULL<<pos[c[q]];
      if(maxg<99 && need>0 && ngaps(F,G&~F)>maxg) goto nxt;
      { int dup=0; for(int a=1;a<ns;a++){ u64 G2=rot(G,stab[a]*step); if(G2<G){dup=1;break;} } if(dup) goto nxt;
      }
      { int sti=0; for(int a=0;a<ns;a++) if(rot(G,stab[a]*step)==G) sti++;
        nv++; fprintf(mp,"%llx %llx\n",F,G); if(nv>=capv){capv*=2; stI=realloc(stI,capv*sizeof(int));} stI[nv]=sti; }
      { u64 X=G&~F, sub=X; while(1){ u64 Hs=F|sub; u64 cH=canon(Hs); int h=hm_get(&H,cH); if(h<0){fprintf(stderr,"missing set\n");exit(1);}
          if(ln[h]==lc[h]){lc[h]=lc[h]?2*lc[h]:4; lst[h]=realloc(lst[h],lc[h]*sizeof(int));} lst[h][ln[h]++]=nv;
          if(!sub) break; sub=(sub-1)&X; } }
      nxt:; int q=need-1; while(q>=0 && c[q]==m-need+q) q--; if(q<0) break; c[q]++; for(int t=q+1;t<need;t++) c[t]=c[t-1]+1; }
  }
  fclose(mp);
  int cmpi(const void*x,const void*y);
  long ncl=0, extra=0;
  for(int pass=0;pass<2;pass++){
    long nxtv=nv;
    if(pass==1) printf("p cnf %ld %ld\n",nv+extra,ncl);
    long cnt=0, ex=0;
    for(int h=0;h<nr;h++){ int L=ln[h]; int *a=lst[h]; int sz=__builtin_popcountll(reps[h]);
      if(pass==0) qsort(a,L,sizeof(int),cmpi);
      int b[1<<16]; int nb=0;
      int sth=0; for(int g=0;g<ord;g++) if(rot(reps[h],g*step)==reps[h]) sth++;
      for(int p=0;p<L;){ int q=p; while(q<L && a[q]==a[p]) q++; if((long)(q-p)*sth/stI[a[p]]>1){ cnt++; if(pass) printf("-%d 0\n",a[p]); } else { if(nb<(1<<16)) b[nb++]=a[p]; else {fprintf(stderr,"list too long\n"); exit(1);} } p=q; }
      if(sz<d){ cnt++; if(pass){ for(int q=0;q<nb;q++) printf("%d ",b[q]); printf("0\n"); } }
      if(nb<=1) continue;
      if(nb<=5){ cnt+= (long)nb*(nb-1)/2; if(pass) for(int p=0;p<nb;p++) for(int q=p+1;q<nb;q++) printf("-%d -%d 0\n",b[p],b[q]); }
      else { cnt+= 3L*(nb-2)+2; ex+=nb-1; if(pass){ long s0=nxtv+1; nxtv+=nb-1;
          printf("-%d %ld 0\n",b[0],s0);
          for(int i=1;i<nb-1;i++){ printf("-%d %ld 0\n",b[i],s0+i); printf("-%ld %ld 0\n",s0+i-1,s0+i); printf("-%d -%ld 0\n",b[i],s0+i-1); }
          printf("-%d -%ld 0\n",b[nb-1],s0+nb-2); } }
    }
    if(pass==0){ ncl=cnt; extra=ex; }
  }
  fprintf(stderr,"r=%d d=%d step=%d (group order %d) maxgaps=%d set-orbits=%d interval-orbits=%ld\n",r,d,step,ord,maxg,nr,nv);
  return 0; }
int cmpi(const void*x,const void*y){ int a=*(int*)x,b=*(int*)y; return a<b?-1:a>b; }
