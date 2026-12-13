// Strict equal-mass pair obstruction. Use C++20 with 128-bit integers.
#include "../qutrit-flagged-jung/dyadic.hpp"
using Box=std::array<I,4>;
const I r=rat(59,1000),p=root(I(1)-sqr(r)),l=rat(89,100),L=sqr(l);
template<class F> F triple(const F& x,const F& y,const F& u,const F& v,
                           F& sum){
    F a[3]={x,y,root(I(1)-sqr(x))*root(I(1)-sqr(y))-x*y};
    F R[3]={F(1),u,v},d[3],e[3],s[3],A[3],B[3],E[3],m[3];
    for(int i=0;i<3;i++){
        int j=(i+1)%3,k=(i+2)%3;
        d[i]=root(I(1)-sqr(a[i]));
        s[i]=R[j]+R[k];
        e[i]=(R[j]-R[k])/s[i];
        A[i]=p*d[i]+r*a[i]; B[i]=(p*a[i]-r*d[i])*e[i];
        E[i]=sqr(A[i])+sqr(B[i])-L;
    }
    for(int k=0;k<3;k++){
        int i=(k+1)%3,j=(k+2)%3;
        F dot=-a[k]*(A[i]*A[j]+B[i]*B[j])+d[k]*(B[i]*A[j]-A[i]*B[j]);
        m[k]=(dot-rat(1,2)*(E[i]*s[i]/s[j]+E[j]*s[j]/s[i]))/L;
    }
    sum=I(1)+m[0]+m[1]+m[2];
    return I(1)+I(2)*m[0]*m[1]*m[2]-sqr(m[0])-sqr(m[1])-sqr(m[2]);
}
template<class F> I enclose(const F& z,I mid,const Box& b){
    for(int i=0;i<4;i++){
        I w=b[i]-b[i].mid();
        mid=mid+z.g[i]*w;
    }
    return mid;
}
int leaf(const Box& box){
    auto [x,y,u,v]=box;
    if(x.lo>y.hi)return 0;
    I a[3]={x,y,root(I(1)-sqr(x))*root(I(1)-sqr(y))-x*y};
    if(a[2].hi<y.lo)return 0;
    I R[3]={1,u,v};
    for(int i=0;i<3;i++){
        int j=(i+1)%3,k=(i+2)%3;
        I e=(R[j]-R[k])/(R[j]+R[k]);
        if((sqr(p)*(I(1)-sqr(a[i])*(I(1)-sqr(e)))-L).lo>=0)return 1;
    }
    if(x.rad()>ONE/150||y.rad()>ONE/150||u.rad()>u.center()/8||v.rad()>v.center()/8)return -1;
    I S;
    I D=triple(x.mid(),y.mid(),u.mid(),v.mid(),S);
    if(S.hi>0||D.hi>0)return -1;
    Jet s;
    Jet t=triple(Jet(x,0),Jet(y,1),Jet(u,2),Jet(v,3),s);
    I sw=enclose(s,S,box);
    I dw=enclose(t,D,box);
    if(sw.hi<=0&&dw.hi<=0)return 2;
    return -1;
}
long long tally[3];int depth=0;
void run(const Box& box,int h){
    int code=-1;
    try{code=leaf(box);}catch(Unresolved&){}
    if(code>=0){tally[code]++;depth=std::max(depth,h);return;}
    int k=0;double best=-1.;
    for(int i=0;i<4;i++){
        double score=i<2?14*box[i].rad():double(box[i].rad())/box[i].val();
        if(score>best)best=score,k=i;
    }
    if(h>110||box[k].hi-box[k].lo<=1){
        std::cerr<<"unresolved at "<<h;
        for(auto x:box)std::cerr<<" "<<x.val();
        std::cerr<<"\n";throw Unresolved{};
    }
    Box b=box;
    b[k]=box[k].left();run(b,h+1);
    b[k]=box[k].right();run(b,h+1);
}
int main(){
    if((sqr(p)*(I(1)-sqr(rat(45,100)))-L).lo<=0)return 1;
    run({hull(rat(45,100),rat(1,2)),hull(rat(45,100),rat(3,5)),hull(rat(1,5),I(5)),hull(rat(1,5),I(5))},0);
    std::cout<<"PASS bits "<<SHIFT<<" order "<<tally[0]<<" distance "<<tally[1]<<" disks "<<tally[2]<<" depth "<<depth<<"\n";
}
