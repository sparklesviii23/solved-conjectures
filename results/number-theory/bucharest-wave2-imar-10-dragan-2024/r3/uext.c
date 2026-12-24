/* uext.c: beam search for a counterexample to statement U (proof_r3.md):
     x in I(u,v), d(u,y) = d(u,x), d(v,y) = d(v,x)+1  ==>  d(x,y) <= i+1,
   and more generally to the strict one-sided bound  kp := max (d(x,y) - b) over a = 0, b >= 1 (and mirror)  <= alpha.
   Moves: add one vertex z with N(z) a nonempty subset of N[c] for some vertex c (this keeps all old distances).
   Constraint: alpha(G) <= I (checked incrementally on quadruples containing z).  Objective (lexicographic):
   kp, then the number T of tight U-configurations (a=0,b=1, d=I+1) with p >= I+1 and q >= I, then random.
   Reports any graph with kp >= I+1 (counterexample to strict Theorem 1) or with a U-violation.
   usage: ./uext I BEAM LEVELS SEED MAXCAND < base.txt     (base: one block 'name n m' + edges) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define NMAX 64
typedef uint64_t u64;
typedef struct { int n; u64 adj[NMAX]; unsigned char d[NMAX][NMAX]; int kp; long T; double key; } G;
static int I;
static u64 rs=88172645463325252ULL; static u64 rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static void apsp(G*g){ int n=g->n; for(int s=0;s<n;s++){ u64 seen=1ULL<<s, fr=seen; for(int j=0;j<n;j++) g->d[s][j]=255; g->d[s][s]=0; int dist=0;
  while(fr){ u64 nf=0; for(u64 f=fr; f; f&=f-1){ int j=__builtin_ctzll(f); nf|=g->adj[j]; } nf&=~seen; dist++; for(u64 f=nf; f; f&=f-1) g->d[s][__builtin_ctzll(f)]=dist; seen|=nf; fr=nf; } } }
/* full alpha defect check: returns max defect (stops early once > cap) */
static int alpha_full(G*g,int cap){ int n=g->n,best=0; for(int v=0;v<n;v++) for(u64 f=g->adj[v]; f; f&=f-1){ int w=__builtin_ctzll(f);
   for(int u=0;u<n;u++) if(g->d[u][w]==g->d[u][v]+1) for(int x=0;x<n;x++) if(g->d[v][x]==g->d[w][x]+1){ int df=g->d[u][v]+1+g->d[w][x]-g->d[u][x]; if(df>best){best=df; if(best>cap) return best;} } } return best; }
/* alpha defect over quadruples containing z (z = n-1) */
static int alpha_z(G*g,int cap){ int n=g->n,z=n-1,best=0;
  for(int v=0;v<n;v++) for(u64 f=g->adj[v]; f; f&=f-1){ int w=__builtin_ctzll(f);
    if(v==z||w==z){ for(int u=0;u<n;u++) if(g->d[u][w]==g->d[u][v]+1) for(int x=0;x<n;x++) if(g->d[v][x]==g->d[w][x]+1){ int df=g->d[u][v]+1+g->d[w][x]-g->d[u][x]; if(df>best){best=df; if(best>cap) return best;} } }
    else { int u=z; if(g->d[u][w]==g->d[u][v]+1) for(int x=0;x<n;x++) if(g->d[v][x]==g->d[w][x]+1){ int df=g->d[u][v]+1+g->d[w][x]-g->d[u][x]; if(df>best){best=df; if(best>cap) return best;} }
           int x=z; if(g->d[v][x]==g->d[w][x]+1) for(int u2=0;u2<n;u2++) if(g->d[u2][w]==g->d[u2][v]+1){ int df=g->d[u2][v]+1+g->d[w][x]-g->d[u2][x]; if(df>best){best=df; if(best>cap) return best;} } } }
  return best; }
/* score over configurations; if zonly, only those containing z=n-1 (old ones were scored before) */
static void score(G*g,int zonly,int*kp,long*T,int*uviol){ int n=g->n,z=n-1; int best=-99; long t=0; int uv=0;
  for(int u=0;u<n;u++) for(int v=0;v<n;v++){ if(u==v) continue; int D=g->d[u][v];
    for(int x=0;x<n;x++){ if(g->d[u][x]+g->d[x][v]!=D) continue; int p=g->d[u][x], q=g->d[v][x];
      for(int y=0;y<n;y++){ if(zonly && u!=z && v!=z && x!=z && y!=z) continue; if(g->d[u][y]!=p) continue; int b=g->d[v][y]-q; if(b<1) continue;
        int e=g->d[x][y]-b; if(e>best) best=e; if(b==1){ if(g->d[x][y]>=I+2) uv=1; if(g->d[x][y]==I+1 && p>=I+1 && q>=I) t++; } } } }
  *kp=best; *T=t; *uviol=uv; }
static void pr(const char*tag,G*g){ printf("%s n=%d edges:",tag,g->n); for(int a=0;a<g->n;a++) for(int b=a+1;b<g->n;b++) if(g->adj[a]>>b&1) printf(" %d-%d",a,b); printf("\n"); fflush(stdout); }
static int cmpk(const void*a,const void*b){ double x=((const G*)a)->key, y=((const G*)b)->key; return x<y?1:x>y?-1:0; }
int main(int argc,char**argv){ if(argc<6){fprintf(stderr,"usage\n");return 1;} I=atoi(argv[1]); int W=atoi(argv[2]), L=atoi(argv[3]); rs^=(u64)atoll(argv[4])*2654435761ULL; long MAXC=atol(argv[5]);
  char name[256]; int n,m; if(scanf("%255s %d %d",name,&n,&m)!=3) return 1; G*g0=calloc(1,sizeof(G)); g0->n=n;
  for(int e=0;e<m;e++){ int a,b; if(scanf("%d %d",&a,&b)!=2) return 1; g0->adj[a]|=1ULL<<b; g0->adj[b]|=1ULL<<a; }
  apsp(g0); int al=alpha_full(g0,99); int uv; score(g0,0,&g0->kp,&g0->T,&uv); printf("base %s n=%d alpha=%d kp=%d T=%ld\n",name,n,al,g0->kp,g0->T); fflush(stdout);
  if(al>I){ printf("base alpha > I\n"); return 0; }
  G*beam=malloc(sizeof(G)*W); int nb=1; beam[0]=*g0; G*cand=malloc(sizeof(G)*MAXC); long tested=0, found=0;
  for(int lev=0; lev<L; lev++){ long nc=0; long seenc=0;
    for(int bi=0; bi<nb; bi++){ G*b=&beam[bi]; if(b->n>=NMAX) continue; int nn=b->n;
      for(int c=0;c<nn;c++){ u64 cl=b->adj[c]|(1ULL<<c); int k=__builtin_popcountll(cl); int idx[NMAX]; int t=0; for(u64 f=cl;f;f&=f-1) idx[t++]=__builtin_ctzll(f);
        long nsub = k<=10 ? (1L<<k)-1 : 1023; 
        for(long s=1; s<=nsub; s++){ u64 S=0; if(k<=10){ for(int j=0;j<k;j++) if(s>>j&1) S|=1ULL<<idx[j]; } else { for(int j=0;j<k;j++) if(rnd()&1) S|=1ULL<<idx[j]; if(!S) continue; }
          /* require c in S or |S|>=2 to avoid duplicates of pendant-like moves only from other centres */
          G h; h.n=nn+1; memcpy(h.adj,b->adj,sizeof(u64)*nn); h.adj[nn]=S; for(u64 f=S;f;f&=f-1) h.adj[__builtin_ctzll(f)]|=1ULL<<nn;
          for(int a=0;a<nn;a++) memcpy(h.d[a],b->d[a],nn); 
          for(int a=0;a<nn;a++){ int mn=255; for(u64 f=S;f;f&=f-1){ int s2=__builtin_ctzll(f); if(b->d[a][s2]<mn) mn=b->d[a][s2]; } h.d[a][nn]=h.d[nn][a]=mn+1; } h.d[nn][nn]=0;
          tested++; if(alpha_z(&h,I)>I) continue; int kp; long T; int uvl; score(&h,1,&kp,&T,&uvl); if(kp<b->kp) kp=b->kp; h.kp=kp; h.T=b->T+T;
          if(kp>=I+1||uvl){ found++; if(found<=5){ pr(uvl?"FOUND_U_VIOLATION":"FOUND_KP",&h); int a2=alpha_full(&h,99); printf("  check: full alpha=%d\n",a2);} }
          h.key = 1e6*h.kp + (h.T<999?h.T:999) + (rnd()%1000)/1000.0;
          seenc++; if(nc<MAXC) cand[nc++]=h; else { long r=rnd()%seenc; if(r<MAXC) cand[r]=h; } } } }
    if(nc==0){ printf("level %d: no candidates\n",lev); break; }
    qsort(cand,nc,sizeof(G),cmpk); nb = nc<W?nc:W;
    /* keep diversity: take top W/2 and W/2 random others */
    for(int j=0;j<nb;j++){ if(j<W/2||nc<=W) beam[j]=cand[j]; else beam[j]=cand[W/2+rnd()%(nc-W/2)]; }
    { int kq; long Tq; int uq; score(&beam[0],0,&kq,&Tq,&uq); printf("level %d n=%d cand=%ld(seen %ld) tested=%ld best kp=%d T=%ld found=%ld [check beam0: alpha=%d kp=%d T=%ld]\n",lev,beam[0].n,nc,seenc,tested,beam[0].kp,beam[0].T,found,alpha_full(&beam[0],99),kq,Tq); } fflush(stdout);
    if(found) break; }
  return 0; }
