// Enclosure of the Fourier integral lower bound. See research.md.
#include "interval.hpp"
using namespace std;
I c(double a){return {down(a),up(a)};}
I clip(I x){return {max(x.l,0.),max(x.h,0.)};}
I minI(I x,I y){return {min(x.l,y.l),min(x.h,y.h)};}
const I A=sqr(piI())/6, B=root(piI()/2);
I gaussian(I w,int k){
    I a=B/root(w);
    for(int j=1;j<=k;j++)a=a*(2*j-1)/w;
    return a;
}
I halfpow(I r,int k){return root(r)*powi(r,k);}
I positive(I w,int k,I r){
    return gaussian(w,k+1)-r*gaussian(w,k)+2*halfpow(r,k+1)/((2*k+1)*(2*k+3));
}
I tail(I w,I x){
    return expI(-w*sqr(x)/2)*(x/w+1/(x*sqr(w)));
}
I boundL(I b,I t){
    I total, best=b;
    for(int R=2;R<=20;R++){
        I f;
        for(int i=1;i<R;i++)
            f=f+(1-I(i)/R)*(i==1?A*expI(c(.54)*t):I(2)/i+t)/i;
        best=minI(best,b/R+f);
    }
    return best;
}
long long skipped=0,passed=0;
double margin=100;
int deepest=0;
bool extra=false;
// b=t*j, l=t*expected number of cycles=ratio*b.
bool box(I b,I ratio,int depth,bool display=false){
    I l=ratio*b,v=b+2*A,sig=v+c(1.02)*l;
    I t=minI(c(.30),minI(b/(extra?9:16),root((A+c(1.16)*b+c(1.04)*l)/(extra?25600:8000))));
    if(l.l>boundL(b,t).h){skipped++;return true;}
    I M=A+b+c(.99)*l-c(.51)*t;
    I r=(root(A)/2+2*sqr(t)/M)*sig/halfpow(M,1);
    I h=t/sig;
    I x0=I(.25)/root(h);
    I w0=(v-c(.51)*t-c(.1)*sqr(t)*b-c(.005)*b)/sig;
    I w=w0+c(.919)*clip(l-b*t)/sig;
    I wc=w-v/sig/16,wb=w0-v/sig/16;
    if(min(wb.l,wc.l)<=.10||r.h>1.01||x0.l<2)return false;
    I a=sqr(c(1.015))*l/sig;
    I z=h*sqr((A+c(.17)*t+c(.34)*b+c(.39)*l)/sig);
    I sd=c(.513)*root(clip(l*t))/sig;
    auto cost=[&](int k,I W,I Wc){
        return positive(W,k,r)+h*v/(2*sig)*positive(Wc,k+2,r);
    };
    I lead=B*(1-r);
    I L1=(1-w)*halfpow(r,2)/15+h*v/sig*halfpow(r,3)/35;
    I L2=a/2*cost(1,w,wc)+z/2*cost(3,w,wc);
    I L3=sd*(cost(1,w0,wb)+2*halfpow(r,2)/15+h*v/sig*halfpow(r,4)/63);
    I L4=sqr(t)*h/12*gaussian(wb,2);
    I L5=tail(1,x0);
    I L6=tail((c(2.70)+c(.81)*b)/sig,x0);
    auto middle=[&](double u,double C){
        return tail((2*c(C)+c(.18)*b)/sig,I(u)/root(h));
    };
    I L7=middle(.375,1.23)+middle(.50,.97)+middle(.75,.73);
    I L8=I(8)/3/halfpow(h,1)*expI((-c(.69)-c(.07)*b)/t);
    auto farther=[&](int q,double C,double D){
        return I(q*q*q)/3/halfpow(h,1)*expI(-c(C)/t-c(D)*b);
    };
    I L9=farther(3,.77,.21)+farther(6,.88,.29)+farther(10,.96,.37);
    I t1=minI(t,c(.97)/4.5);
    I L10=powi(piI(),3)/3*halfpow(sig/powi(t1,3),1)*expI(-c(.97)/t1-c(.4)*b);
    I loss=L1+L2+L3+L4+L5+L6+L7+L8+L9+L10;
    if(display)cerr<<"b "<<b<<" l "<<l<<" t "<<t<<" lead "<<lead<<" loss "<<loss<<" r "<<r<<" w "<<w<<" x0 "<<x0<<endl;
    if(lead.l<=loss.h)return false;
    passed++;
    deepest=max(deepest,depth);
    margin=min(margin,down(lead.l-loss.h));
    return true;
}
void cover(I b,I ratio,int depth){
    if(box(b,ratio,depth))return;
    if(depth>40){
        box(b,ratio,depth,true);abort();
    }
    double dx=(b.h-b.l)/b.h,dy=ratio.h-ratio.l;
    if(dx>dy/2){
        double m=(b.l+b.h)/2;
        cover({b.l,m},ratio,depth+1);
        cover({m,b.h},ratio,depth+1);
    }else{
        double m=(ratio.l+ratio.h)/2;
        cover(b,{ratio.l,m},depth+1);
        cover(b,{m,ratio.h},depth+1);
    }
}
int main(){
    startI();
    for(double lo=1./32;lo<512;lo*=2){
        margin=100;
        cover({lo,2*lo},{0,1},0);
        cout<<lo<<" to "<<2*lo<<" margin >= "<<margin<<" cumulative boxes "<<passed<<" excluded "<<skipped<<" depth "<<deepest<<endl;
    }
    extra=true; margin=100;
    cover({1./64,.25},{0,1},0);
    cout<<"additional j=9..15 cases: margin >= "<<margin<<" cumulative boxes "<<passed<<" excluded "<<skipped<<" depth "<<deepest<<endl;
}
