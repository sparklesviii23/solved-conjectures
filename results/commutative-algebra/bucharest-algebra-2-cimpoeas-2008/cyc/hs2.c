// HS(r,d): do the subsets of Z_r meeting every d-1 cyclically consecutive positions, of size <= d,
// split into Boolean intervals [F,G] with |G| = d exactly?  Writes DIMACS to stdout, map to argv[3].
// variables: one per pair (F,G), F in S, |F|<=d, G ⊇ F, |G| = d (G automatically in S).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
int r,d,w,t0;
int hits(u64 s){ for(int t=0;t<r;t++){ int ok=0; for(int q=0;q<w;q++) if(s>>((t+q)%r)&1){ok=1;break;} if(!ok) return 0;} return 1; }
// enumerate subsets of size <= d that hit
u64 *sets; int ns=0, cap=1<<20;
void rec(int pos,int cnt,u64 s){ if(cnt>d) return; if(pos==r){ if(hits(s)){ if(ns==cap){cap*=2; sets=realloc(sets,cap*8);} sets[ns++]=s;} return;}
  // pruning: if a full window of zeros already completed before pos, stop
  if(pos>=w){ int z=1; for(int q=1;q<=w;q++) if(s>>(pos-q)&1){z=0;break;} if(z) return; }
  rec(pos+1,cnt,s); rec(pos+1,cnt+1,s|(1ULL<<pos)); }
int cmp(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b; return x<y?-1:x>y;}
int idx(u64 s){ int lo=0,hi=ns-1; while(lo<=hi){int m=(lo+hi)/2; if(sets[m]==s) return m; if(sets[m]<s) lo=m+1; else hi=m-1;} return -1; }
int main(int argc,char**argv){ r=atoi(argv[1]); d=atoi(argv[2]); w=d-1; if(argc>4){w=atoi(argv[4]);} sets=malloc(cap*8); rec(0,0,0); qsort(sets,ns,8,cmp);
  // count vars: for each F (|F|<=d), each G ⊇ F with |G|=d
  // membership lists: for each set H (|H|<=d), list of vars (F,G) with F ⊆ H ⊆ G
  int **lst=calloc(ns,sizeof(int*)); int *ln=calloc(ns,sizeof(int)), *lc=calloc(ns,sizeof(int));
  FILE *mp=fopen(argv[3],"w"); long nv=0;
  int pos[64];
  for(int i=0;i<ns;i++){ u64 F=sets[i]; int f=__builtin_popcountll(F); int need=d-f;
    int m=0; for(int t=0;t<r;t++) if(!(F>>t&1)) pos[m++]=t;
    // choose need positions from m
    int c[64]; for(int q=0;q<need;q++) c[q]=q;
    while(1){ u64 G=F; for(int q=0;q<need;q++) G|=1ULL<<pos[c[q]];
      nv++; fprintf(mp,"%llu %llu\n",F,G);
      // all H with F ⊆ H ⊆ G
      u64 X=G&~F; u64 sub=X; while(1){ u64 H=F|sub; int h=idx(H); if(h<0){fprintf(stderr,"missing\n");exit(1);}
         if(ln[h]==lc[h]){lc[h]=lc[h]?2*lc[h]:4; lst[h]=realloc(lst[h],lc[h]*sizeof(int));} lst[h][ln[h]++]=nv;
         if(sub==0) break; sub=(sub-1)&X; }
      int q=need-1; while(q>=0 && c[q]==m-need+q) q--; if(q<0) break; c[q]++; for(int t=q+1;t<need;t++) c[t]=c[t-1]+1; }
  }
  fclose(mp);
  // clauses: each H with |H|<d: exactly one; |H|==d: at most one (pairwise is too big -> sequential)
  long ncl=0; long extra=0;
  for(int h=0;h<ns;h++){ int L=ln[h]; int sz=__builtin_popcountll(sets[h]); if(sz<d) ncl++; if(L>1) ncl+= (L<=5)? (long)L*(L-1)/2 : 3L*(L-1)-1, extra+=(L<=5)?0:L-1; }
  printf("p cnf %ld %ld\n",nv+extra,ncl);
  long nxt=nv;
  for(int h=0;h<ns;h++){ int L=ln[h]; int *a=lst[h]; int sz=__builtin_popcountll(sets[h]);
    if(sz<d){ for(int q=0;q<L;q++) printf("%d ",a[q]); printf("0\n"); }
    if(L<=1) continue;
    if(L<=5){ for(int p=0;p<L;p++) for(int q=p+1;q<L;q++) printf("-%d -%d 0\n",a[p],a[q]); }
    else { long s0=nxt+1; nxt+=L-1; // s_i for i=0..L-2
      printf("-%d %ld 0\n",a[0],s0);
      for(int i=1;i<L-1;i++){ printf("-%d %ld 0\n",a[i],s0+i); printf("-%ld %ld 0\n",s0+i-1,s0+i); printf("-%d -%ld 0\n",a[i],s0+i-1); }
      printf("-%d -%ld 0\n",a[L-1],s0+L-2); }
  }
  fprintf(stderr,"r=%d d=%d sets(|S|<=d)=%d vars=%ld\n",r,d,ns,nv);
  return 0; }
