/* Core routines: exact Stanley depth of squarefree I_D and S/I_D via interval partitions
   (exact cover, dancing links), and depth of S/I_D via Hochster's formula (ranks mod a large prime).
   Squarefree monomials = subsets of [n] = bitmasks.  D = down-set (simplicial complex), U = complement up-set. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXN 12
#define MAXS (1<<MAXN)
static inline int pc(unsigned x){return __builtin_popcount(x);}

/* ---------------- DLX exact cover ---------------- */
typedef struct { int *L,*R,*U,*D,*C,*S,*rowid; int n; int cap; } DLX;
static DLX X;
static long long dlx_nodes, dlx_limit;
static int *dlx_sol; static int dlx_depth;

static void dlx_init(int nitems,int cap){
  if(X.cap<cap+nitems+1){
    X.cap=cap+nitems+1;
    X.L=realloc(X.L,sizeof(int)*X.cap); X.R=realloc(X.R,sizeof(int)*X.cap);
    X.U=realloc(X.U,sizeof(int)*X.cap); X.D=realloc(X.D,sizeof(int)*X.cap);
    X.C=realloc(X.C,sizeof(int)*X.cap); X.rowid=realloc(X.rowid,sizeof(int)*X.cap);
    X.S=realloc(X.S,sizeof(int)*X.cap);
  }
  for(int i=0;i<=nitems;i++){X.L[i]=i-1;X.R[i]=i+1;X.U[i]=i;X.D[i]=i;X.S[i]=0;X.C[i]=i;}
  X.L[0]=nitems; X.R[nitems]=0; X.n=nitems+1;
}
static void dlx_addrow(int *items,int m,int rid){ /* items 1-based */
  int first=-1;
  for(int j=0;j<m;j++){
    int c=items[j]; int x=X.n++;
    X.C[x]=c; X.rowid[x]=rid; X.U[x]=X.U[c]; X.D[x]=c; X.D[X.U[c]]=x; X.U[c]=x; X.S[c]++;
    if(first<0){first=x;X.L[x]=x;X.R[x]=x;} else {X.L[x]=X.L[first];X.R[x]=first;X.R[X.L[first]]=x;X.L[first]=x;}
  }
}
static void cover(int c){
  X.R[X.L[c]]=X.R[c]; X.L[X.R[c]]=X.L[c];
  for(int i=X.D[c];i!=c;i=X.D[i]) for(int j=X.R[i];j!=i;j=X.R[j]){X.D[X.U[j]]=X.D[j];X.U[X.D[j]]=X.U[j];X.S[X.C[j]]--;}
}
static void uncover(int c){
  for(int i=X.U[c];i!=c;i=X.U[i]) for(int j=X.L[i];j!=i;j=X.L[j]){X.S[X.C[j]]++;X.D[X.U[j]]=j;X.U[X.D[j]]=j;}
  X.R[X.L[c]]=c; X.L[X.R[c]]=c;
}
static int dlx_search(int k){
  if(X.R[0]==0) {dlx_depth=k; return 1;}
  if(++dlx_nodes>dlx_limit) return -1;
  int c=X.R[0],s=X.S[c];
  for(int j=X.R[c];j!=0;j=X.R[j]) if(X.S[j]<s){s=X.S[j];c=j;if(s<=1)break;}
  if(s==0) return 0;
  cover(c);
  for(int r=X.D[c];r!=c;r=X.D[r]){
    dlx_sol[k]=X.rowid[r];
    for(int j=X.R[r];j!=r;j=X.R[j]) cover(X.C[j]);
    int res=dlx_search(k+1);
    for(int j=X.L[r];j!=r;j=X.L[j]) uncover(X.C[j]);
    if(res!=0){uncover(c); return res;}
  }
  uncover(c); return 0;
}

/* P: membership array over subsets of [n] (convex set: here a down-set or up-set).
   Decide: P has a partition into intervals [F,G] (inside P) with |G|>=k.
   Lemma T: equivalent to: elements of P of size<=k partition into intervals with |G|=k.
   Returns 1 yes, 0 no, -1 node limit.  If sol!=NULL and yes, writes intervals (F<<16|G) and count. */
static int idx[MAXS];
static int rowF[1<<20], rowG[1<<20];
static int part_k(const unsigned char *P,int n,int k,long long limit,int *outF,int *outG,int *outm){
  int N=1<<n, ni=0;
  for(int s=0;s<N;s++){ idx[s]=0; if(P[s]&&pc(s)<=k) idx[s]=++ni; }
  if(ni==0){ if(outm)*outm=0; return 1; }
  /* every element of size<=k must lie below some k-element of P */
  static unsigned char below[MAXS];
  memset(below,0,N);
  int cap=0;
  for(int G=0;G<N;G++) if(P[G]&&pc(G)==k){
    for(int F=G;;F=(F-1)&G){ if(P[F]){below[F]=1;cap+=1<<(k-pc(F));} if(F==0)break; }
  }
  for(int s=0;s<N;s++) if(P[s]&&pc(s)<=k&&!below[s]) return 0;
  dlx_init(ni,cap+16);
  int rid=0; int items[1<<MAXN];
  for(int G=0;G<N;G++) if(P[G]&&pc(G)==k){
    for(int F=G;;F=(F-1)&G){
      if(P[F]){
        /* interval [F,G] must lie in P: check all members */
        int m=0, ok=1; int D=G&~F;
        for(int T=D;;T=(T-1)&D){ int s=F|T; if(!P[s]){ok=0;break;} items[m++]=idx[s]; if(T==0)break; }
        if(ok){ rowF[rid]=F; rowG[rid]=G; dlx_addrow(items,m,rid); rid++; }
      }
      if(F==0)break;
    }
  }
  static int solbuf[MAXS]; dlx_sol=solbuf; dlx_nodes=0; dlx_limit=limit;
  int r=dlx_search(0);
  if(r==1&&outm){ *outm=dlx_depth; for(int i=0;i<dlx_depth;i++){outF[i]=rowF[solbuf[i]];outG[i]=rowG[solbuf[i]];} }
  return r;
}

/* ---------------- depth via Hochster ---------------- */
#define PR 2147483629ULL
static uint64_t md(uint64_t a){return a%PR;}
static uint64_t pw(uint64_t a,uint64_t e){uint64_t r=1;a%=PR;while(e){if(e&1)r=md(r*a);a=md(a*a);e>>=1;}return r;}
/* rank of boundary map C_j -> C_{j-1} of link (faces given as list), mod PR */
static int rank_mod(uint64_t *M,int rows,int cols){
  int r=0;
  for(int c=0;c<cols&&r<rows;c++){
    int p=-1; for(int i=r;i<rows;i++) if(M[(size_t)i*cols+c]){p=i;break;}
    if(p<0) continue;
    if(p!=r) for(int j=0;j<cols;j++){uint64_t t=M[(size_t)p*cols+j];M[(size_t)p*cols+j]=M[(size_t)r*cols+j];M[(size_t)r*cols+j]=t;}
    uint64_t inv=pw(M[(size_t)r*cols+c],PR-2);
    for(int i=r+1;i<rows;i++){ uint64_t f=M[(size_t)i*cols+c]; if(!f)continue; f=md(f*inv);
      for(int j=c;j<cols;j++){ M[(size_t)i*cols+j]=md(M[(size_t)i*cols+j]+PR-md(f*M[(size_t)r*cols+j])); } }
    r++;
  }
  return r;
}
/* reduced Betti numbers of complex given by membership array L (down-set) over n vertices; fills b[-1..n] as b[j+1] */
static int faces_by_dim[MAXN+2][1<<MAXN]; static int nf[MAXN+2];
static void red_betti(const unsigned char *L,int n,int maxj,int *b){
  int N=1<<n; for(int j=0;j<=n+1;j++) nf[j]=0;
  for(int s=0;s<N;s++) if(L[s]){int d=pc(s); faces_by_dim[d][nf[d]++]=s;}  /* d = dim+1 */
  /* chain groups C_{d-1} indexed by size d, d=0 is the empty face (reduced) */
  int rk[MAXN+3]; for(int i=0;i<=n+2;i++) rk[i]=0;
  static int pos[MAXS];
  for(int d=1;d<=n && d<=maxj+2;d++){ /* boundary from size d to size d-1 */
    if(nf[d]==0||nf[d-1]==0){rk[d]=0;continue;}
    for(int i=0;i<nf[d-1];i++) pos[faces_by_dim[d-1][i]]=i;
    int rows=nf[d], cols=nf[d-1];
    uint64_t *M=calloc((size_t)rows*cols,sizeof(uint64_t));
    for(int i=0;i<rows;i++){ int s=faces_by_dim[d][i]; int sign=0;
      for(int v=0;v<n;v++) if(s>>v&1){ int t=s&~(1<<v); M[(size_t)i*cols+pos[t]] = (sign&1)? PR-1:1; sign++; } }
    rk[d]=rank_mod(M,rows,cols); free(M);
  }
  /* reduced homology in dim j (faces of size j+1): nf[j+1]-rk[j+1]-rk[j+2] */
  for(int j=-1;j<=maxj;j++){ int d=j+1; if(d>n){b[j+1]=0;continue;} b[j+1]=nf[d]-rk[d]-(d+1<=n?rk[d+1]:0); }
}
/* depth of K[D] = min over faces F of |F|+1+min{j : Htilde_j(lk F) != 0} */
static int depth_SR(const unsigned char *D,int n){
  int N=1<<n, best=n+5; static unsigned char lk[MAXS]; int b[MAXN+3];
  /* faces in increasing size order improves pruning little; just loop */
  for(int F=0;F<N;F++) if(D[F]){
    int f=pc(F); if(f>=best) continue;
    int maxj=best-f-2; if(maxj< -1) continue;
    int rest=(N-1)&~F; int m=0; int map[MAXN]; for(int v=0;v<n;v++) if(rest>>v&1) map[m++]=v;
    int M=1<<m; memset(lk,0,M);
    for(int t=0;t<M;t++){ int s=0; for(int i=0;i<m;i++) if(t>>i&1) s|=1<<map[i]; if(D[s|F]) lk[t]=1; }
    red_betti(lk,m,maxj,b);
    for(int j=-1;j<=maxj;j++) if(b[j+1]){ if(f+1+j<best) best=f+1+j; break; }
  }
  return best;
}

/* ---------------- counting obstruction ---------------- */
static long long binom_ll(int a,int b){ if(b<0||a<b) return 0; long long r=1; for(int i=1;i<=b;i++) r=r*(a-b+i)/i; return r; }
/* necessary condition: a_i = sum_j (-1)^(i-j) C(k-j,i-j) u_j >= 0 for all i<=k */
static int count_ok(const unsigned char *P,int n,int k){
  long long u[MAXN+1]={0}; int N=1<<n; for(int s=0;s<N;s++) if(P[s]&&pc(s)<=k) u[pc(s)]++;
  for(int i=0;i<=k;i++){ long long a=0; for(int j=0;j<=i;j++){ long long t=binom_ll(k-j,i-j)*u[j]; a+=((i-j)&1)?-t:t; } if(a<0) return 0; }
  return 1;
}


/* ---------------- Euler obstruction (Lemmas E and R of result.md) ----------------
   A partition of P with tops >= k gives, after complementation x -> [n]\x, a partition of C = {[n]\x : x in P} with
   bottoms <= beta = n-k, which restricts to every W (bottoms kept).  In each restriction the signed count of C cap 2^W
   equals the signed count of the singleton intervals, whose sizes are <= beta.  Returns 0 if some W violates this. */
static int euler_ok(const unsigned char *P,int n,int k){
  int N=1<<n, full=N-1, beta=n-k; static unsigned char C[MAXS];
  for(int s=0;s<N;s++) C[s]=P[full&~s];
  for(int W=0;W<N;W++){
    long long sum=0, ne=0, no=0;
    for(int x=W;;x=(x-1)&W){ if(C[x]){ int c=pc(x); sum+=(c&1)?-1:1; if(c<=beta){ if(c&1) no++; else ne++; } } if(x==0)break; }
    if(sum>ne||sum<-no) return 0;
  }
  return 1;
}

/* ---------------- SAT via cadical (encoding A: one var per interval [F,G], |G|=k) ---------------- */
static int sat_tlimit=60;
static const char *CADICAL="cadical";
static int sat_k(const unsigned char *P,int n,int k){
  int N=1<<n;
  /* enumerate options */
  int nopt=0; static int oF[1<<20], oG[1<<20];
  for(int G=0;G<N;G++) if(P[G]&&pc(G)==k)
    for(int F=G;;F=(F-1)&G){ if(P[F]){ int ok=1,D=G&~F; for(int T=D;;T=(T-1)&D){ if(!P[F|T]){ok=0;break;} if(T==0)break; }
        if(ok){oF[nopt]=F;oG[nopt]=G;nopt++;} } if(F==0)break; }
  /* cover lists per item */
  static int *cov[MAXS]; static int ncov[MAXS];
  for(int s=0;s<N;s++) ncov[s]=0;
  for(int o=0;o<nopt;o++){ int F=oF[o],D=oG[o]&~F; for(int T=D;;T=(T-1)&D){ ncov[F|T]++; if(T==0)break; } }
  for(int s=0;s<N;s++){ cov[s]= ncov[s]? malloc(sizeof(int)*ncov[s]) : NULL; }
  static int fill[MAXS]; for(int s=0;s<N;s++) fill[s]=0;
  for(int o=0;o<nopt;o++){ int F=oF[o],D=oG[o]&~F; for(int T=D;;T=(T-1)&D){ int s=F|T; cov[s][fill[s]++]=o+1; if(T==0)break; } }
  /* count clauses: for each item with P and size<=k: ALO + AMO (sequential counter, aux vars) */
  int nv=nopt; long long ncl=0;
  for(int s=0;s<N;s++) if(P[s]&&pc(s)<=k){ int m=ncov[s]; if(m==0){ for(int t=0;t<N;t++) free(cov[t]); return 0; } ncl+=1; if(m<=6) ncl+=m*(m-1)/2; else { nv+=m-1; ncl+=3*(long long)m-4; } }
  char cmd[512]; snprintf(cmd,sizeof cmd,"%s -q -t %d - >/dev/null",CADICAL,sat_tlimit);
  FILE *f=popen(cmd,"w");
  fprintf(f,"p cnf %d %lld\n",nv,ncl);
  int aux=nopt;
  for(int s=0;s<N;s++) if(P[s]&&pc(s)<=k){ int m=ncov[s]; int *c=cov[s];
    for(int i=0;i<m;i++) fprintf(f,"%d ",c[i]); fprintf(f,"0\n");
    if(m<=6){ for(int i=0;i<m;i++) for(int j=i+1;j<m;j++) fprintf(f,"-%d -%d 0\n",c[i],c[j]); }
    else { /* sequential counter: s_i <-> some of x_1..x_i */
      int base=aux; aux+=m-1;
      fprintf(f,"-%d %d 0\n",c[0],base+1);
      for(int i=1;i<m-1;i++){ fprintf(f,"-%d %d 0\n",c[i],base+i+1); fprintf(f,"-%d %d 0\n",base+i,base+i+1); fprintf(f,"-%d -%d 0\n",c[i],base+i); }
      fprintf(f,"-%d -%d 0\n",c[m-1],base+m-1);
    } }
  int st=pclose(f); int code=(st>>8)&0xff;
  for(int t=0;t<N;t++) free(cov[t]);
  if(code==10) return 1; if(code==20) return 0; return -1;
}
