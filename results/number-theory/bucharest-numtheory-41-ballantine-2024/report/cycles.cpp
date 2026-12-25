// Certificate for the residual log-characteristic bounds in cycles.md.
#include "interval.hpp"
#include <array>
#include <cstdlib>
using namespace std;
constexpr int H=22,Q=12,terms=16;
using Poly=array<I,H+1>;
using Short=array<I,Q+1>;
I choose[33][33], zeta[terms+1], weight[terms+1];
long long cases=0, centers=0, entries=0;
void prepare(){
    startI();
    for(int i=0;i<=32;++i){
        choose[i][0]=1;
        for(int j=1;j<=i;++j)choose[i][j]=choose[i-1][j-1]+choose[i-1][j];
    }
    mpfr_t z;
    mpfr_init2(z,80);
    for(int i=1;i<=terms;i++){
        mpfr_zeta_ui(z,2*i,MPFR_RNDD);
        zeta[i].l=mpfr_get_d(z,MPFR_RNDD);
        mpfr_zeta_ui(z,2*i,MPFR_RNDU);
        zeta[i].h=mpfr_get_d(z,MPFR_RNDU);
        weight[i]=(i%2 ? -1 : 1)*zeta[i]/(i*powi(piI(),2*i));
    }
    mpfr_clear(z);
}
// [x^(j-1)] d/dx log(exp(h(1+x))-1), j>=1.
// All c[n] in the reciprocal series alternate in sign.
void logseries(I h,I em,Poly &out){
    Poly c{},f{};
    I h0=inv(1-em), ratio=h0*em;
    c[0]=f[0]=1;
    for(int j=1;j<=H;j++){
        out[j]=h*h0*c[j-1];
        f[j]=-h*f[j-1]/j;
        I s;
        for(int i=1;i<=j;i++)s=s+f[i]*c[j-i];
        c[j]=ratio*s;
    }
}
// Unnormalized Taylor series of psi(d0*(1+x)), from k with (k-1)d0<80.
Poly series(double d0,int r,I lambda){
    ++centers;
    Poly sum{},base{};
    sum[0]=1;
    I d=d0,h=d*lambda*2,em=r?expI(-h):I(0);
    if(r)logseries(h,em,base);
    int last=int(80/d0)+1;
    assert((last*d).l>79.99 && (last*d).h<102.1);
    for(int k=2;k<=last;k++){
        ++entries;
        Poly L{},a{};
        if(r){
            I e=expI(-h*k);
            logseries(h*k,e,L);
            a[0]=powi(k*expI(-h*(k-1))*(1-em)/(1-e),r);
            for(int j=1;j<=H;j++)L[j]=(base[j]-L[j])*r;
        }else{
            // Reciprocal r in the real interval lambda, possibly containing 0.
            L[0]=L[1]=-d*(k-1);
            I zz=sqr(k*d*lambda);
            I t=sqr(k*d)*lambda;
            for(int m=1;m<=terms;m++){
                I w=weight[m]*t*(1-inv(powi(I(k),2*m)));
                for(int j=0;j<=min(2*m,H);j++) L[j]=L[j]+w*choose[2*m][j];
                t=t*zz;
            }
            // On |x|<=.70 omitted logarithm <1e-12, Cauchy for coefficients.
            for(int j=0;j<=H;j++)L[j]=inflate(L[j],(I(1e-12)/powi(I(.699),j)).h);
            a[0]=expI(L[0]);
            for(int j=1;j<=H;j++)L[j]=L[j]*j;
        }
        sum[0]=sum[0]+a[0];
        for(int j=1;j<=H;j++){
            I s;
            for(int i=1;i<=j;i++)s=s+L[i]*a[j-i];
            a[j]=s/j;
            sum[j]=sum[j]+a[j];
        }
    }
    I bound=inv(1-expI(-I(.299)*d));
    for(int j=0;j<=H;j++)sum[j]=inflate(sum[j],(bound*4e-11/powi(I(.699),j)).h);
    return sum;
}
bool residual(const Short &c,I d,I w,bool verbose){
    // w = u^2 in [0,1/16], v=-iu. psi(d(1+v))/psi(d)=1-wX+iu(D-wY).
    I X=c[Q],Y=-c[Q-1];
    for(int i=Q-2;i>=2;i-=2)X=c[i]-w*X;
    for(int i=Q-3;i>=3;i-=2)Y=-c[i]-w*Y;
    // Remaining Taylor tail: normalized bound 20/3 on |v|<=.70.
    I rem=I(6.68)*powi(w,5)/(powi(I(.699),13)*(1-I(.375)/.699));
    X=inflate(X,.375*rem.h);
    Y=inflate(Y,rem.h);
    I D=-c[1], P=1-w*X, Q0=D-w*Y;
    if(P.l<.75)return false;
    I F=Q0/P, K=2*X-w*sqr(X)-sqr(Q0);
    if(w.l>=.0625)return K.l>-.0999;
    I e=w*K, a=w*sqr(F);
    if(mag(e)>.2 || mag(a)>.2)return false;
    I damping=K*inflate(1+e/2+sqr(e)/3,(powi(I(mag(e)),3)/3).h);
    I at=inflate(I(1)/3-a/5+sqr(a)/7,(powi(I(mag(a)),3)/7).h);
    I cubic=(D*X-Y)/P-powi(F,3)*at;
    I arg=D+w*cubic;
    if(verbose)cerr<<" d "<<d<<" D "<<D<<" damp "<<damping<<" arg "<<arg<<" cubic "<<cubic<<" w "<<w<<endl;
    return D.l>-.001 && D.h<1.009 && (D+d).l>.9951 &&
        damping.l>-.0049 && damping.h<1.0199 && (d.l>.5 || damping.l>.91999) &&
        arg.l>-.0049 && arg.h<1.0099 && mag(cubic)<.38999;
}
bool band(const Short &c,I d,int depth,I w,bool verbose){
    if(residual(c,d,w,verbose)){++cases;return true;}
    if(!depth)return false;
    double m=(w.l+w.h)*.5;
    return band(c,d,depth-1,{w.l,m},verbose)&&band(c,d,depth-1,{m,w.h},verbose);
}
bool strip(const Poly& a,I d0,I delta,int depth,bool verbose){
    Short c{};
    // Tail after degree H on |v|=.1 in x=delta+(1+delta)v.
    I bound=inv(1-expI(-I(.299)*d0)), rad=bound*2e-16;
    I d=d0*(1+delta);
    for(int j=0;j<=Q;j++){
        I s;
        for(int i=H;i>=j;i--)s=s*delta+choose[i][j]*a[i];
        c[j]=inflate(s*powi(1+delta,j),rad.h);
        rad=rad*10;
    }
    assert(c[0].l>0);
    for(int j=1;j<=Q;j++)c[j]=c[j]/c[0];
    if(band(c,d,depth>=4?1:4,I(0,.0625),verbose && depth==0) &&
       band(c,d,depth>=4?1:4,I(.0625,.140625),verbose && depth==0))return true;
    if(!depth)return false;
    double mid=(delta.l+delta.h)*.5;
    return strip(a,d0,{delta.l,mid},depth-1,verbose) && strip(a,d0,{mid,delta.h},depth-1,verbose);
}
void block(double d0,int r,I lam,int count){
    // No t cutoff needed for the estimates.
    auto p=series(d0,r,lam);
    if(strip(p,d0,{-.03125,.03125},9,false))return;
    if(!r && count){
        double m=(lam.l+lam.h)*.5;
        block(d0,r,{lam.l,m},count-1);
        block(d0,r,{m,lam.h},count-1);
        return;
    }
    cerr<<"FAIL r "<<r<<" lambda "<<lam<<" d0 "<<d0<<endl;
    strip(p,d0,{-.03125,.03125},9,true);
    abort();
}
int main(int argc,char **argv){
    prepare();
    int first=argc>1?atoi(argv[1]):0,last=argc>2?atoi(argv[2]):159;
    for(int r=first;r<=last;r++){
        double d=1./64;
        for(;;){
            if(r && (I(d)*(1-.03125)).l>(I(.151)*r).h)break;
            block(d,r,r?I(1)/r:I(0,(I(1)/160).h),12);
            if((I(d)*(1+.03125)).l>=20)break;
            double e=d*1.0625;
            assert((I(e)*(1-.03125)).h<(I(d)*(1+.03125)).l);
            d=e;
        }
        if(r%20==0 || r==last)cout<<"through r "<<r<<" centers "<<centers<<" summands "<<entries<<" residual checks "<<cases<<endl;
    }
}
