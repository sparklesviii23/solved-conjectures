/* Combinatorial depth of squarefree quotients I/J (Hochster-type formula)
   and exhaustive search for Question 1 of D. Popescu, "Depth in a pathological case".

   Depth formula used (relative Stanley-Reisner module K[Delta_J, Delta_I] = I/J):
     depth I/J = min { |F| + j + 1 : H_j(C^F; K) != 0 },
   where for F subset [n], C^F has basis { G subset [n]\F : F u G in P }, P = squarefree
   monomials of I \ J, G in homological degree |G|-1, and boundary
   dG = sum_k (-1)^k (G - g_k) (terms outside the basis dropped).
   Ranks over Q: max of ranks modulo three primes near 2^31 (exact when the Hadamard
   bound of the matrix is below p1*p2*p3; checked, violations counted as FLAG).
   Ranks over F_2 computed directly.

   Modes:
     eval  : stdin lines  "n f_1,...,f_r ; j_1,...,j_s"  (each monomial a bitmask)
             prints depth over Q and over F_2 for each line.
     search n d i : exhaustive search (see result.md).
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>

#define MAXN 9
#define MAXS (1<<MAXN)
static const uint64_t PR[3] = {2147483647ULL, 2147483629ULL, 2147483587ULL};
static long flagcount = 0;

static int n;
static unsigned char inP[MAXS];   /* squarefree monomials of I \ J */
static unsigned char inI[MAXS];

static uint64_t pw(uint64_t a, uint64_t e, uint64_t p){uint64_t r=1;a%=p;while(e){if(e&1)r=r*a%p;a=a*a%p;e>>=1;}return r;}

/* rank of rows x cols matrix (entries in {-1,0,1}) modulo p; p==2 handled too */
static int rank_mod(int rows, int cols, const signed char *M, uint64_t p){
  static uint64_t A[256*256];
  if(rows==0||cols==0) return 0;
  for(int a=0;a<rows;a++)for(int b=0;b<cols;b++){int v=M[a*cols+b];A[a*cols+b]=(uint64_t)((v%(long)p+(long)p)%(long)p);}
  int rk=0;
  for(int c=0;c<cols&&rk<rows;c++){
    int piv=-1;for(int a=rk;a<rows;a++)if(A[a*cols+c]){piv=a;break;}
    if(piv<0)continue;
    if(piv!=rk)for(int b=0;b<cols;b++){uint64_t t=A[piv*cols+b];A[piv*cols+b]=A[rk*cols+b];A[rk*cols+b]=t;}
    uint64_t inv=pw(A[rk*cols+c],p-2,p); if(p==2) inv=1;
    for(int a=rk+1;a<rows;a++){uint64_t f=A[a*cols+c];if(!f)continue;f=f*inv%p;
      for(int b=c;b<cols;b++){A[a*cols+b]=(A[a*cols+b]+(p-f)*A[rk*cols+b])%p;}}
    rk++;
  }
  return rk;
}
/* rank over Q: max over three primes; flag if Hadamard bound not below product */
static int rank_Q(int rows,int cols,const signed char *M,int colnz){
  if(rows==0||cols==0) return 0;
  int r=0;for(int k=0;k<3;k++){int t=rank_mod(rows,cols,M,PR[k]);if(t>r)r=t;}
  double mm = rows<cols?rows:cols;
  if(0.5*mm*log((double)colnz) >= 64.0) flagcount++;
  return r;
}

static int popc(int x){return __builtin_popcount(x);}

/* homology dims of C^F in degrees j=-1..top over field (char 0 if p==0 else 2).
   Returns smallest j with H_j != 0, or 99 if none up to jmax. Only j<=jmax tested. */
static int first_nonzero(int F, int jmax, int charp){
  int comp=((1<<n)-1)&~F;
  /* list basis by size k=|G|, k=0..jmax+2 */
  static int B[MAXN+2][256]; int cnt[MAXN+2]; static int idx[MAXS];
  int kmax=jmax+2; if(kmax>n-popc(F)) kmax=n-popc(F);
  for(int k=0;k<=MAXN+1;k++)cnt[k]=0;
  /* iterate subsets of comp */
  for(int G=comp;;G=(G-1)&comp){ int k=popc(G); if(k<=kmax && inP[F|G]){idx[G]=cnt[k];B[k][cnt[k]++]=G;} if(G==0)break; }
  int any=0; for(int k=0;k<=kmax;k++) if(cnt[k]) any=1; if(!any) return 99;
  /* rank of d_k : C(size k) -> C(size k-1), k>=1 */
  int rk[MAXN+3]; for(int k=0;k<=MAXN+2;k++) rk[k]=0;
  static signed char M[256*256];
  int need[MAXN+3]; for(int k=0;k<=MAXN+2;k++)need[k]=0;
  for(int k=1;k<=kmax;k++){
    int rows=cnt[k-1], cols=cnt[k];
    if(rows==0||cols==0){rk[k]=0;continue;}
    memset(M,0,rows*cols);
    for(int c=0;c<cols;c++){int G=B[k][c]; int s=0;
      for(int v=0;v<n;v++) if(G>>v&1){ int H=G&~(1<<v); if(inP[F|H]) M[idx[H]*cols+c]=(s&1)?-1:1; s++; }}
    rk[k]= charp? rank_mod(rows,cols,M,2) : rank_Q(rows,cols,M,k);
  }
  for(int j=-1;j<=jmax;j++){ int k=j+1; if(k>kmax-1 && k>kmax) break;
    int h = cnt[k] - rk[k] - (k+1<=kmax? rk[k+1]:0);
    if(k+1>kmax && k+1<=n-popc(F)) { /* need rank of next map: compute it */
      /* only happens if jmax+2 > kmax, i.e., limited by n; then no next */
    }
    if(h>0) return j;
  }
  return 99;
}

/* depth over char 0 (charp=0) or 2 (charp=1); returns min(depth, cap) */
static int depth_cap(int cap,int charp){
  int best=cap;
  /* order F by decreasing size is not needed for correctness */
  for(int F=0;F<(1<<n);F++){
    int f=popc(F); int jmax=best-f-2; if(jmax<-1) continue;
    int j=first_nonzero(F,jmax,charp);
    if(j!=99 && f+j+1<best) best=f+j+1;
  }
  return best;
}

/* ---------------- eval mode ---------------- */
static void eval_mode(void){
  char line[8192];
  while(fgets(line,sizeof line,stdin)){
    if(line[0]=='#'||line[0]=='\n') continue;
    int nn; char *p=line; nn=strtol(p,&p,10); n=nn;
    int fs[256],nf=0,js[256],nj=0;
    while(*p && *p!=';'){ while(*p==' '||*p==',')p++; if(*p==';'||!*p||*p=='\n')break; fs[nf++]=strtol(p,&p,10);}
    if(*p==';')p++;
    while(*p && *p!='\n'){ while(*p==' '||*p==',')p++; if(!*p||*p=='\n')break; js[nj++]=strtol(p,&p,10);}
    for(int s=0;s<(1<<n);s++){ int a=0,b=0; for(int k=0;k<nf;k++) if((fs[k]&s)==fs[k]) a=1; for(int k=0;k<nj;k++) if((js[k]&s)==js[k]) b=1; inI[s]=a; inP[s]=a&&!b; }
    printf("%d %d\n", depth_cap(99,0), depth_cap(99,1));
  }
}

/* ---------------- search mode ---------------- */
static int nd, D;           /* number of d-subsets, D=d+i+1 */
static int dsub[128];
static int dindex[MAXS];
static int perms[40320][MAXN]; static int nperm=0;
static int pimg[40320][128];  /* image index of each d-subset */
static void gen_perms(int k,int *a,int used){ if(k==n){memcpy(perms[nperm++],a,sizeof(int)*n);return;} for(int v=0;v<n;v++) if(!(used>>v&1)){a[k]=v;gen_perms(k+1,a,used|1<<v);} }
static int mapset(int s,int *pm){int t=0;for(int v=0;v<n;v++) if(s>>v&1) t|=1<<pm[v]; return t;}

/* is mask (bitset over d-subset indices, as array of 2 uint64) minimal among images */
typedef struct {uint64_t w[2];} bs;
static int bs_less(bs a,bs b){ if(a.w[1]!=b.w[1]) return a.w[1]<b.w[1]; return a.w[0]<b.w[0]; }
static int canonical(bs m){
  int idxs[128],k=0; for(int t=0;t<nd;t++) if(m.w[t>>6]>>(t&63)&1) idxs[k++]=t;
  for(int q=1;q<nperm;q++){ bs im={{0,0}}; for(int a=0;a<k;a++){int t=pimg[q][idxs[a]]; im.w[t>>6]|=1ULL<<(t&63);} if(bs_less(im,m)) return 0; }
  return 1;
}


/* canonical test 2: degrees non-increasing in the vertex label, and the mask minimal among the
   images under permutations that preserve the blocks of equal degree.  Every isomorphism class
   has exactly one representative passing this test. */
static int blk_start[MAXN], blk_end[MAXN], nblk; static int cperm[MAXN]; static uint64_t cmask; static int cbad;
static int cfl[128], ncfl;
static void cperm_rec(int b){
  if(cbad) return;
  if(b==nblk){ uint64_t im=0; for(int k=0;k<ncfl;k++){ int s=0; for(int v=0;v<n;v++) if(cfl[k]>>v&1) s|=1<<cperm[v]; im|=1ULL<<dindex[s]; } if(im<cmask) cbad=1; return; }
  /* enumerate all permutations of block b positions via Heap-like recursion over arrangement */
  int len=blk_end[b]-blk_start[b]; int a[MAXN]; for(int k=0;k<len;k++) a[k]=blk_start[b]+k;
  int c[MAXN]; for(int k=0;k<len;k++) c[k]=0;
  for(int k=0;k<len;k++) cperm[blk_start[b]+k]=a[k];
  cperm_rec(b+1);
  int k=1; while(k<len && !cbad){ if(c[k]<k){ int sw= (k%2==0)?0:c[k]; int t=a[sw]; a[sw]=a[k]; a[k]=t; for(int z=0;z<len;z++) cperm[blk_start[b]+z]=a[z]; cperm_rec(b+1); c[k]++; k=1; } else { c[k]=0; k++; } }
}
static int canonical2(uint64_t mm){
  int deg[MAXN]; for(int v=0;v<n;v++) deg[v]=0; ncfl=0;
  for(int t=0;t<nd;t++) if(mm>>t&1){ cfl[ncfl++]=dsub[t]; for(int v=0;v<n;v++) if(dsub[t]>>v&1) deg[v]++; }
  for(int v=0;v+1<n;v++) if(deg[v]<deg[v+1]) return 0;
  nblk=0; for(int v=0;v<n;){ int w=v; while(w<n && deg[w]==deg[v]) w++; blk_start[nblk]=v; blk_end[nblk]=w; nblk++; v=w; }
  cmask=mm; cbad=0; cperm_rec(0); return !cbad;
}
static long stat_inst=0, stat_T=0, stat_cex=0, stat_cex2=0, stat_skipped=0;
static int Aset[256], nA;
static int fl[128], nfl;
static long TLIMIT=1L<<26;


static int MODE_BRUTE=0, Dt=0;
static int chk[256][512], nchk[256];
static long stat_nodes=0;
typedef unsigned __int128 u128;
static u128 mask128(int k){ return k>=128? ~(u128)0 : (((u128)1<<k)-1); }
static void report(u128 T,int d,int i){
  stat_cex++;
  if(Dt==D || getenv("PRINTALL")){ printf("CEX0 n=%d d=%d i=%d gens:",n,d,i); for(int k=0;k<nfl;k++)printf(" %d",fl[k]); printf(" T:"); for(int q=0;q<nA;q++) if(T>>q&1) printf(" %d",Aset[q]);
    for(int s=0;s<(1<<n);s++) inP[s]=0;
    for(int q=0;q<nA;q++) if(T>>q&1){ int t=Aset[q]; for(int s=t;;s=(s-1)&t){ if(inI[s]) inP[s]=1; if(s==0)break;} }
    printf(" depth0=%d depth2=%d\n", depth_cap(99,0), depth_cap(99,1)); fflush(stdout);} 
}
static int checkF(int F,u128 T){
  int comp=((1<<n)-1)&~F;
  for(int G=comp;;G=(G-1)&comp){ int s=F|G; int x=0; if(inI[s]) for(int q=0;q<nA;q++) if((T>>q&1)&&(Aset[q]&s)==s){x=1;break;} inP[s]=x; if(G==0)break; }
  /* generators must lie in P */
  for(int k=0;k<nfl;k++) if(fl[k]==F && !inP[F]) return 0;
  return first_nonzero(F, Dt-popc(F)-2, 0)==99;
}
/* monotone necessary condition: for F with |F|<=d-1, H_{d-1-|F|}(C^F)=0 is preserved when
   P_{d+1} grows (the degree-(d-1-|F|) chains are the generators containing F, fixed), so it
   can be tested on the largest possible P, the down-closure of T together with all undecided
   elements of A. */
static int monoF[512], nmono=0, dglob=0;
static int mono_ok(u128 Tmax){
  for(int s=0;s<(1<<n);s++) inP[s]=0;
  for(int q=0;q<nA;q++) if(Tmax>>q&1){ int t=Aset[q]; for(int s=t;;s=(s-1)&t){ if(inI[s]) inP[s]=1; if(s==0)break;} }
  for(int k=0;k<nmono;k++){ int F=monoF[k]; if(first_nonzero(F, dglob-1-popc(F), 0)!=99) return 0; }
  return 1;
}
static long NODELIM=0, inst_nodes=0, stat_unfinished=0; static int aborted=0;
static void bt(int q,u128 T,int d,int i){
  stat_nodes++; inst_nodes++;
  if(NODELIM && inst_nodes>NODELIM){ aborted=1; return; }
  if(q==nA){ if(T){ stat_T++; report(T,d,i);} return; }
  for(int b=0;b<2;b++){
    u128 T2 = b? (T|((u128)1<<q)) : T;
    if(!b){ u128 rest = mask128(nA) & ~mask128(q+1); if(!mono_ok(T2|rest)) continue; }
    int ok=1; for(int c=0;c<nchk[q];c++) if(!checkF(chk[q][c],T2)){ok=0;break;}
    if(ok) bt(q+1,T2,d,i);
  }
}

/* witness types: (|F|, j, kind) kind 0: F in P, 1: F not in I (F in Delta_I) */
static long wcount[MAXN+1][MAXN+2][2]; static long winst=0; static long wnone=0;
static long wcombo[1<<12];
static void witness_stats(void){
  int seen[MAXN+1][MAXN+2][2]; memset(seen,0,sizeof seen); int any=0;
  for(int F=0;F<(1<<n);F++){ int f=popc(F); int jmax=D-1-f-1; if(jmax<-1) continue;
    int j=first_nonzero(F,jmax,0); if(j==99) continue; int kind= inI[F]?0:1; seen[f][j+1][kind]=1; any=1; }
  winst++; if(!any) wnone++;
  for(int a=0;a<=MAXN;a++)for(int b=0;b<=MAXN+1;b++)for(int c=0;c<2;c++) if(seen[a][b][c]) wcount[a][b][c]++;
}
static void witness_print(void){
  printf("WITNESS instances=%ld none=%ld\n",winst,wnone);
  for(int a=0;a<=MAXN;a++)for(int b=0;b<=MAXN+1;b++)for(int c=0;c<2;c++) if(wcount[a][b][c]) printf("  |F|=%d j=%d %s : %ld\n",a,b-1,c?"F_notin_I":"F_in_P",wcount[a][b][c]);
}
static void search_mode(int dd,int ii,int nmin_r){
  int d=dd,i=ii; D=d+i+1; if(Dt<=0||Dt>D) Dt=D;
  nd=0; for(int s=0;s<(1<<n);s++) if(popc(s)==d){dindex[s]=nd;dsub[nd++]=s;}
  int a[MAXN]; gen_perms(0,a,0);
  for(int q=0;q<nperm;q++) for(int t=0;t<nd;t++) pimg[q][t]=dindex[mapset(dsub[t],perms[q])];
  int full=(1<<n)-1;
  uint64_t total = (nd>=64)? 0 : (1ULL<<nd);
  if(nd>63){fprintf(stderr,"too many\n");return;}
  int RMAX = getenv("RMAX")? atoi(getenv("RMAX")) : 0; NODELIM = getenv("NODELIM")? atol(getenv("NODELIM")) : 0;
  int rcur = i+1; uint64_t mm = RMAX? ((1ULL<<rcur)-1) : 0;
  for(;;){
    if(RMAX){ /* next combination of size rcur (Gosper), then increase rcur */
      static int started=0; if(started){ uint64_t c=mm&-mm, rr=mm+c; mm=(((rr^mm)>>2)/c)|rr; if(mm>=(1ULL<<nd)){ rcur++; if(rcur>RMAX||rcur>nd) break; mm=(1ULL<<rcur)-1; } } started=1;
    } else { mm++; if(mm>=total) break; }
    bs m={{mm,0}};
    if(!RMAX && (mm & ((1ULL<<24)-1))==0){ fprintf(stderr,"progress %llu/%llu\n",(unsigned long long)(mm>>24),(unsigned long long)(total>>24)); }
    int r=__builtin_popcountll(mm); if(r<i+1) continue;
    int un=0; nfl=0; for(int t=0;t<nd;t++) if(mm>>t&1){un|=dsub[t]; fl[nfl++]=dsub[t];}
    if(un!=full) continue;
    if(getenv("CANON1")? !canonical(m) : !canonical2(mm)) continue;
    stat_inst++;
    for(int s=0;s<(1<<n);s++){int x=0; for(int k=0;k<nfl;k++) if((fl[k]&s)==fl[k]){x=1;break;} inI[s]=x;}
    /* L: degree d+i, at least i+1 generators below, union = s */
    static unsigned char inL[MAXS];
    for(int s=0;s<(1<<n);s++){ inL[s]=0; if(popc(s)!=d+i||!inI[s]) continue; int c=0,u=0; for(int k=0;k<nfl;k++) if((fl[k]&s)==fl[k]){c++;u|=fl[k];} if(c>=i+1&&u==s) inL[s]=1; }
    nA=0;
    for(int s=0;s<(1<<n);s++){ if(popc(s)!=D||!inI[s]) continue; int ok=1; for(int v=0;v<n;v++) if(s>>v&1){int t=s&~(1<<v); if(inI[t]&&!inL[t]){ok=0;break;}} if(ok) Aset[nA++]=s; }
    /* every f must be below some element of A */
    int okf=1; for(int k=0;k<nfl;k++){int c=0; for(int q=0;q<nA;q++) if((fl[k]&Aset[q])==fl[k]){c=1;break;} if(!c){okf=0;break;}}
    if(!okf) continue;
    { /* sort A in lex order of sorted vertex tuples: key = bit-reversed mask, descending */
      for(int a=0;a<nA;a++) for(int b=a+1;b<nA;b++){ int ka=0,kb=0; for(int v=0;v<n;v++){ if(Aset[a]>>v&1) ka|=1<<(n-1-v); if(Aset[b]>>v&1) kb|=1<<(n-1-v);} if(kb>ka){int t=Aset[a];Aset[a]=Aset[b];Aset[b]=t;} } }
    if(nA>128 || (MODE_BRUTE && nA>=40)){ stat_skipped++; printf("SKIP nA=%d\n",nA); continue; }
    if(MODE_BRUTE){
      if((1UL<<nA) > (unsigned long)TLIMIT){ stat_skipped++; printf("SKIP nA=%d\n",nA); continue; }
      for(uint64_t T=1; T < (1ULL<<nA); T++){
        int cov=1; for(int k=0;k<nfl;k++){int c=0; for(int q=0;q<nA;q++) if((T>>q&1)&&(fl[k]&Aset[q])==fl[k]){c=1;break;} if(!c){cov=0;break;}}
        if(!cov) continue;
        stat_T++;
        for(int s=0;s<(1<<n);s++) inP[s]=0;
        for(int q=0;q<nA;q++) if(T>>q&1){ int t=Aset[q]; for(int s=t;;s=(s-1)&t){ if(inI[s]) inP[s]=1; if(s==0)break;} }
        if(MODE_BRUTE==2){ if(depth_cap(D,0)==D-1) witness_stats(); continue; }
        int dep=depth_cap(Dt,0);
        if(dep>=Dt) report(T,d,i);
      }
    } else {
      /* backtracking: condition at F depends only on T restricted to A-elements containing F */
      for(int q=0;q<nA;q++) nchk[q]=0;
      for(int F=0;F<(1<<n);F++){ int last=-1; for(int q=0;q<nA;q++) if((Aset[q]&F)==F) last=q; if(last<0) continue;
        if(Dt-popc(F)-2 < -1) continue; chk[last][nchk[last]++]=F; }
      nmono=0; dglob=d; for(int F=0;F<(1<<n);F++){ if(popc(F)>d-1) continue; int sub=0; for(int k=0;k<nfl;k++) if((fl[k]&F)==F){sub=1;break;} if(sub && Dt>=d+1) monoF[nmono++]=F; }
      long n0=stat_nodes; inst_nodes=0; aborted=0; if(mono_ok(mask128(nA))) bt(0,0,d,i);
      if(aborted){ stat_unfinished++; printf("UNFINISHED nA=%d gens:",nA); for(int k=0;k<nfl;k++)printf(" %d",fl[k]); printf("\n"); fflush(stdout);}
      if(stat_nodes-n0>1000000){ printf("HEAVY nA=%d nodes=%ld gens:",nA,stat_nodes-n0); for(int k=0;k<nfl;k++)printf(" %d",fl[k]); printf("\n"); fflush(stdout);}
    }
  }
  if(MODE_BRUTE==2) witness_print();
  printf("SUMMARY RMAX=%d n=%d d=%d i=%d target=%d mode=%s genclasses=%ld Tcount=%ld hits=%ld nodes=%ld skipped=%ld unfinished=%ld flags=%ld\n",RMAX,n,d,i,Dt,MODE_BRUTE?"brute":"bt",stat_inst,stat_T,stat_cex,stat_nodes,stat_skipped,stat_unfinished,flagcount);
}


/* ---------------- anneal mode: heuristic search for larger n ---------------- */
static uint64_t rs=88172645463325252ULL;
static uint64_t rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static double urand(void){ return (rnd()>>11)*(1.0/9007199254740992.0); }
/* sum of homology dims of C^F (mod p1) in degrees j=-1..jmax */
static int defect(int F,int jmax){
  if(jmax<-1) return 0;
  int comp=((1<<n)-1)&~F;
  static int B[MAXN+2][256]; int cnt[MAXN+3]; static int idx[MAXS];
  int kmax=jmax+2; if(kmax>n-popc(F)) kmax=n-popc(F);
  for(int k=0;k<=MAXN+2;k++)cnt[k]=0;
  for(int G=comp;;G=(G-1)&comp){ int k=popc(G); if(k<=kmax && inP[F|G]){idx[G]=cnt[k];B[k][cnt[k]++]=G;} if(G==0)break; }
  int rk[MAXN+3]; for(int k=0;k<=MAXN+2;k++) rk[k]=0;
  static signed char M[256*256];
  for(int k=1;k<=kmax;k++){ int rows=cnt[k-1], cols=cnt[k]; if(!rows||!cols) continue;
    memset(M,0,rows*cols);
    for(int c=0;c<cols;c++){int G=B[k][c]; int s=0; for(int v=0;v<n;v++) if(G>>v&1){ int H=G&~(1<<v); if(inP[F|H]) M[idx[H]*cols+c]=(s&1)?-1:1; s++; }}
    rk[k]=rank_mod(rows,cols,M,PR[0]); }
  int tot=0; for(int j=-1;j<=jmax;j++){ int k=j+1; int h=cnt[k]-rk[k]-(k+1<=kmax?rk[k+1]:0); if(h>0) tot+=h; }
  return tot;
}
static int cntsup[MAXS]; static int costF[MAXS];
static void anneal_mode(int d,int i,long restarts,long iters,double dens){
  D=d+i+1; int AT=getenv("ATARGET")?atoi(getenv("ATARGET")):D; int full=(1<<n)-1; long found=0, tried=0; int bestever=1<<30;
  for(long rr=0; rr<restarts; rr++){
    nfl=0; int un=0;
    for(int s=0;s<(1<<n);s++) if(popc(s)==d && urand()<dens){ fl[nfl++]=s; un|=s; }
    if(un!=full || nfl<i+1) continue;
    for(int s=0;s<(1<<n);s++){int x=0; for(int k=0;k<nfl;k++) if((fl[k]&s)==fl[k]){x=1;break;} inI[s]=x;}
    static unsigned char inL[MAXS];
    for(int s=0;s<(1<<n);s++){ inL[s]=0; if(popc(s)!=d+i||!inI[s]) continue; int c=0,u=0; for(int k=0;k<nfl;k++) if((fl[k]&s)==fl[k]){c++;u|=fl[k];} if(c>=i+1&&u==s) inL[s]=1; }
    nA=0; for(int s=0;s<(1<<n);s++){ if(popc(s)!=D||!inI[s]) continue; int ok=1; for(int v=0;v<n;v++) if(s>>v&1){int t=s&~(1<<v); if(inI[t]&&!inL[t]){ok=0;break;}} if(ok&&nA<256) Aset[nA++]=s; }
    int okf=1; for(int k=0;k<nfl;k++){int c=0; for(int q=0;q<nA;q++) if((fl[k]&Aset[q])==fl[k]){c=1;break;} if(!c){okf=0;break;}}
    if(!okf||nA==0) continue;
    tried++;
    static unsigned char inT[256];
    for(int s=0;s<(1<<n);s++){cntsup[s]=0;costF[s]=0;}
    for(int q=0;q<nA;q++){ inT[q]= urand()<0.5; if(inT[q]){int t=Aset[q]; for(int s=t;;s=(s-1)&t){cntsup[s]++; if(s==0)break;}} }
    for(int s=0;s<(1<<n);s++) inP[s]= inI[s] && cntsup[s]>0;
    long cost=0;
    for(int F=0;F<(1<<n);F++){ costF[F]= cntsup[F]? defect(F,AT-popc(F)-2):0; cost+=costF[F]; }
    for(int k=0;k<nfl;k++) if(!cntsup[fl[k]]) cost+=1;
    long best=cost;
    for(long it=0; it<iters && cost>0; it++){
      double temp = 2.0*(1.0 - (double)it/iters)+0.05;
      int q=rnd()%nA; int t=Aset[q]; int dlt = inT[q]? -1: 1;
      inT[q]^=1;
      for(int s=t;;s=(s-1)&t){cntsup[s]+=dlt; inP[s]= inI[s]&&cntsup[s]>0; if(s==0)break;}
      long nc=cost; static int old[1<<MAXN]; int no=0;
      for(int s=t;;s=(s-1)&t){ old[no++]=costF[s]; int c= cntsup[s]? defect(s,AT-popc(s)-2):0; nc+= c-costF[s]; costF[s]=c; if(s==0)break; }
      for(int k=0;k<nfl;k++) if((fl[k]&t)==fl[k]){ if(dlt>0 && cntsup[fl[k]]==1) nc-=1; if(dlt<0 && cntsup[fl[k]]==0) nc+=1; }
      if(nc<=cost || urand()<exp(-(nc-cost)/temp)){ cost=nc; if(cost<best) best=cost; }
      else { /* revert */ inT[q]^=1; int z=0; for(int s=t;;s=(s-1)&t){cntsup[s]-=dlt; inP[s]= inI[s]&&cntsup[s]>0; costF[s]=old[z++]; if(s==0)break;} }
    }
    if(best<bestever) bestever=best;
    if(cost==0){ found++; uint64_t TT=0; printf("ANNEAL-CANDIDATE n=%d d=%d i=%d gens:",n,d,i); for(int k=0;k<nfl;k++) printf(" %d",fl[k]); printf(" T:"); for(int q=0;q<nA;q++) if(inT[q]) printf(" %d",Aset[q]);
      printf(" depth0=%d depth2=%d\n", depth_cap(99,0), depth_cap(99,1)); fflush(stdout); }
  }
  printf("ANNEAL n=%d d=%d i=%d dens=%.2f instances=%ld zero_cost=%ld best_min_cost=%d flags=%ld\n",n,d,i,dens,tried,found,bestever,flagcount);
}
int main(int argc,char**argv){
  if(argc>7 && !strcmp(argv[1],"anneal")){ n=atoi(argv[2]); rs^=(uint64_t)atol(argv[5])*0x9E3779B97F4A7C15ULL; for(int k=0;k<10;k++) rnd(); anneal_mode(atoi(argv[3]),atoi(argv[4]),atol(argv[6]),atol(argv[7]), argc>8?atof(argv[8]):0.5); return 0; }
  if(argc>1 && !strcmp(argv[1],"eval")){ eval_mode(); fprintf(stderr,"flags=%ld\n",flagcount); return 0; }
  if(argc>4 && !strcmp(argv[1],"search")){ n=atoi(argv[2]); if(argc>5) Dt=atoi(argv[5]); if(argc>6) MODE_BRUTE=atoi(argv[6]); if(argc>7) TLIMIT=atol(argv[7]); search_mode(atoi(argv[3]),atoi(argv[4]),0); return 0; }
  fprintf(stderr,"usage: eval | search n d i [target(0=d+i+1) [brute(0/1) [TLIMIT]]]\n"); return 1;
}
