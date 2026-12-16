// Trig-polynomial densities f = (1/2pi)(1 + sum_{n=1}^D (a_n cos nx + b_n sin nx)) >= 0.
// E = sum_{n>=1} |c_n|^2/n with c_n = (a_n - i b_n)/2  => E = sum (a_n^2+b_n^2)/(4n)
// Wt^2 = Var_s(G^{-1}(s) - 2 pi s) computed as \int (x - 2pi G(x))^2 f dx - (\int (x-2piG) f)^2  (s = G(x) substitution)
// Hmu = conjugate function = sum (a_n sin nx - b_n cos nx);  I = \int Hmu^2 f dx
// Report min of E/Wt^2 (T(1/2) <=> >= 1/2) and min of I/E (LSI(1/2) <=> >= 2).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define D 6
#define NG 4096
unsigned long long rs=0x9E3779B97F4A7C15ULL; double rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0); }
static double cs[NG][D+1], sn[NG][D+1];
int eval(const double*a,const double*b,double*E,double*W,double*I){
  double e=0; for(int n=1;n<=D;n++) e+=(a[n]*a[n]+b[n]*b[n])/(4.0*n);
  double h=2*M_PI/NG, G=0, m1=0, m2=0, ii=0, fprev=-1;
  for(int k=0;k<NG;k++){ double x=(k+0.5)*h, f=1, H=0;
    for(int n=1;n<=D;n++){ f+=a[n]*cs[k][n]+b[n]*sn[k][n]; H+=a[n]*sn[k][n]-b[n]*cs[k][n]; }
    if(f<0) return 0; f/=2*M_PI;
    double Gm = G + f*h/2;                 // CDF at midpoint (midpoint rule)
    double y = x - 2*M_PI*Gm; m1+=y*f*h; m2+=y*y*f*h; ii+=H*H*f*h; G+=f*h; }
  *E=e; *W=m2-m1*m1; *I=ii; return 1;
}
int main(){
  for(int k=0;k<NG;k++){ double x=(k+0.5)*2*M_PI/NG; for(int n=0;n<=D;n++){ cs[k][n]=cos(n*x); sn[k][n]=sin(n*x);} }
  double a[D+1]={0},b[D+1]={0},E,W,I;
  a[1]=0.7; eval(a,b,&E,&W,&I); printf("check 1+0.7cos: E=%.6f (a^2/4=%.6f) Wt2=%.6f (a^2/2=%.6f) I=%.6f (a^2/2)\n",E,0.49/4,W,0.49/2,I);
  double bestT=1e9,bestL=1e9,BA[D+1]={0},BB[D+1]={0};
  for(int st=1;st<120;st+=2){
    for(int n=1;n<=D;n++){ a[n]=(rnd()-0.5)*1.2/n; b[n]=(rnd()-0.5)*1.2/n; }
    if(!eval(a,b,&E,&W,&I)) { st--; continue; }
    double rT=E/W, rL=I/E, step=0.1;
    double ta[D+1],tb[D+1];
    for(int it=0;it<20000;it++){ // minimise T-ratio then L-ratio alternately in two separate chains
      for(int n=0;n<=D;n++){ta[n]=a[n];tb[n]=b[n];}
      int n=1+(int)(rnd()*D); ta[n]+=step*(rnd()-0.5); tb[n]+=step*(rnd()-0.5);
      double e,w,i; if(!eval(ta,tb,&e,&w,&i)) continue; if(e<1e-8) continue;
      double obj = (st%2==0)? e/w : i/e, cur=(st%2==0)? rT: rL;
      if(obj<cur){ for(int q=0;q<=D;q++){a[q]=ta[q];b[q]=tb[q];} rT=e/w; rL=i/e; }
      if(it%4000==3999) step*=0.6;
    }
    if(st%2==0 && rT<bestT) bestT=rT; if(st%2==1 && rL<bestL){ bestL=rL; for(int q=0;q<=D;q++){BA[q]=a[q];BB[q]=b[q];} }
  }
  FILE*fo=fopen("best_lsi.txt","w"); for(int n=1;n<=D;n++) fprintf(fo,"%d %.17g %.17g\n",n,BA[n],BB[n]); fclose(fo); printf("min E/Wt^2 found = %.6f (T(1/2) iff >= 0.5)\nmin I/E found   = %.6f (LSI(1/2) iff >= 2)\n",bestT,bestL);
}
