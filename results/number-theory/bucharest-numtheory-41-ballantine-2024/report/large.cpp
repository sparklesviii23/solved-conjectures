// Moments and tilted tail for non-one parts (q=d/n). Exact interval bounds.
#include "interval.hpp"
using namespace std;
void band(int begin,int end,int Z,int J,int C,int V){
    for(int i=begin;i<end;i++){
        I q=I(i,i+1)/10000,p=1-q;
        I R=1+I(47)/100*sqr(p);
        I E,Var,Ei,mu,variance,mgf=1,power=q,tilt=sqr(R);
        for(int k=2;k<=512;k++){
            I s=q+k*p,r=k*p/s,w=power*s;
            I m=w/(1-w),v=m*(1+m);
            E=E+k*m;
            Var=Var+k*k*v;
            Ei=Ei+r*m;
            I diff=k*(k-1)*sqr(p)/s;
            mu=mu+diff*m;
            variance=variance+v*sqr(diff)+m*r*(1-r);
            assert((w*tilt).h<1);
            mgf=mgf*(1-w)/(1-w*tilt);
            power=power*q;
            tilt=tilt*R;
        }
        assert((sqr(E)+Var+1e-8).h<Z*Z && (Ei+1e-8).h<J);
        assert((mu+1e-8).h<C && (variance+1e-8).h<V);
        const int e=i*8000/30000;
        assert((e*(1-1/R)).l>3.5);
        assert((I(1.00002)*mgf*powi(I(8000),3)*root(8000)).h<powi(R,e).l);
    }
    cout<<"q indices "<<begin<<" to "<<end<<" rms Z < "<<Z<<" E i < "<<J<<" center < "<<C<<" variance < "<<V<<" tail verified"<<endl;
}
int main(){
    startI();
    band(500,5000,18,4,4,8);
    band(4900,7000,75,11,10,25);
    band(7000,8000,205,22,17,50);
}
