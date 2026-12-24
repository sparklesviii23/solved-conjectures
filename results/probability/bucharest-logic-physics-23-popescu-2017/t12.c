// Search for counterexample to T(1/2) on the circle, Q=0 (arXiv 1511.05274, Conj. 1):
//   (1/2) Wt^2(mu, alpha) <= E(mu) - E(alpha),  E(mu) = -\iint log|z-w| dmu dmu = sum_{n>=1} |mu^(n)|^2 / n,
//   Wt^2 = Var_{s in [0,1]} ( G^{-1}(s) - 2 pi s ),  G = CDF of the lift (u-independent, see notes.md).
// mu = piecewise-constant density on M equal bins of [0,2pi). Minimise ratio R = E / Wt^2 by random local search.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define M 128
#define NMAX 400000
static double K[M]; // K[d] = sum_n cos(n d h) sinc^2(n h/2) / n  (bin-bin kernel)
static double h;
double energy(const double *m){ double e=0; for(int j=0;j<M;j++) for(int k=0;k<M;k++) e+=m[j]*m[k]*K[(j-k+M)%M]; return e; }
double wt2(const double *m){ // exact integral of H and H^2 over the segments
  double S=0, I1=0, I2=0;
  for(int j=0;j<M;j++){ if(m[j]<=0) { continue; }
    double x0=j*h, a=h/m[j]-2*M_PI; // on s in [S,S+m]: H = x0 + (s-S)*h/m - 2 pi s = (x0 - 2 pi S) + a (s-S)
    double c=x0-2*M_PI*S, L=m[j];
    I1 += c*L + a*L*L/2; I2 += c*c*L + c*a*L*L + a*a*L*L*L/3; S+=L; }
  return I2 - I1*I1;
}
double ratio(const double *m){ return energy(m)/wt2(m); }
unsigned long long rs=88172645463325252ULL; double rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0); }
int main(int argc,char**argv){
  h=2*M_PI/M;
  for(int d=0;d<M;d++){ double s=0; for(int n=NMAX;n>=1;n--){ double z=n*h/2, sc=sin(z)/z; s+=cos(n*d*h)*sc*sc/n; } K[d]=s; }
  // tail bound: sum_{n>NMAX} sinc^2/n <= 4/(h^2) * sum n^-3 <= 2/(h^2 NMAX^2)
  printf("kernel tail bound per entry: %.3e\n", 2/(h*h*(double)NMAX*NMAX));
  double best=1e9, bm[M];
  int starts = argc>1? atoi(argv[1]) : 20;
  for(int st=0; st<starts; st++){
    double m[M]; double tot=0;
    int w = 1 + (int)(rnd()*(M-1)); // arc start of width w bins, plus noise
    for(int j=0;j<M;j++){ m[j] = (j<w? 1.0:0.0) + (st%2? 0.3*rnd():0); tot+=m[j]; }
    for(int j=0;j<M;j++) m[j]/=tot;
    double r=ratio(m), step=0.2;
    for(int it=0; it<200000; it++){
      double c[M]; int j=(int)(rnd()*M), k=(int)(rnd()*M); double t=step*rnd()*m[j];
      for(int i=0;i<M;i++) c[i]=m[i]; c[j]-=t; c[k]+=t;
      double rc=ratio(c); if(rc<r){ r=rc; for(int i=0;i<M;i++) m[i]=c[i]; }
      if(it%20000==19999) step*=0.7;
    }
    printf("start %d (arc width %d bins): ratio %.6f\n", st, w, r);
    if(r<best){ best=r; for(int i=0;i<M;i++) bm[i]=m[i]; }
  }
  printf("BEST ratio E/Wt^2 = %.6f  (T(1/2) needs >= 0.5)\n", best);
  FILE*f=fopen("best_density.txt","w"); for(int i=0;i<M;i++) fprintf(f,"%d %.12e\n",i,bm[i]*M/(2*M_PI)); fclose(f);
  printf("E=%.8f Wt2=%.8f\n", energy(bm), wt2(bm));
  return 0;
}
