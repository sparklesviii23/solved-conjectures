#include "pair.hpp"
#include <chrono>
#include <iomanip>
#include <string>
using namespace std;
struct Form {I at; Vec grad;};
struct Decision {
    const Vec &X;
    double best=-1e90,weight[N]{};
    bool test(const Form&f,const Form&g,Z tick){
        if(tick<0 || tick>LIM)throw std::logic_error("multiplier");
        I x=I::exact(tick),at=f.at+x*g.at;
        Wide diff=Wide(at.lo)*ONE;
        double spread=1; double tmp[N];
        for(int i=0;i<N;++i){
            I t=f.grad[i]+x*g.grad[i];
            Wide cost=Wide(t.mag())*X[i].rad();
            diff-=cost;
            tmp[i]=double(cost);spread+=tmp[i];
        }
        if(diff>0)return true;
        double score=double(diff)/max(spread,1e-30);
        if(score>best){best=score;for(int i=0;i<N;++i)weight[i]=tmp[i]/spread;}
        return false;
    }
    bool solo(const Form&f){return test(f,Form{},0);}
    bool balance(const Form&f,const Form&g){
        for(int i=0;i<N;++i){
            double a=f.grad[i].val(),b=g.grad[i].val();
            if(b==0 || a*b>=0)continue;
            double x=-a/b;
            if(x<10000 && test(f,g,Z(x*ONE)))return true;
        }
        return false;
    }
};
struct Proof {
    Chart C;
    long long boxes=0,steps=0,regular=0,smooth=0,failed=0,cap;
    int maxdep=0;
    Proof(Chart chart,long long limit):C(chart),cap(limit){}
    bool check(const Vec&X,Decision&D){
        Pair<I> qbox(X,C);
        if(qbox.defect().lo>0||qbox.phi().lo>0)return true;
        Vec x;
        std::array<Jet,N> t;
        for(int i=0;i<N;++i){x[i]=X[i].mid();t[i]=Jet(X[i],i);}
        Pair<I> q0(x,C);
        Pair<Jet> qd(t,C);
        ++steps;
        Form pf{q0.phi(),qd.phi().g};
        if(D.solo(pf))return true;
        Form pd;
        if(qbox.prod.lo>0)pd=Form{q0.defect(),qd.defect().g};
        else {
            // each sign is a valid lower bound, including at the cusp
            for(int j:{-1,1}){
                pd=Form{q0.defect(j),qd.defect(j).g};
                if(D.solo(pd)||D.balance(pf,pd))return true;
            }
            return false;
        }
        if(D.solo(pd)||D.balance(pf,pd)){++regular;return true;}
        if(C.mode){
            auto Y=qd.smooth();
            if(Y[1].b.lo>=0){
                Form v{q0.smooth()[0],Y[0].g};
                if(Y[0].b.lo>0||D.solo(v)||D.balance(v,pf)||D.balance(v,pd)){++smooth;return true;}
            }
        }
        return false;
    }
    bool prove(Vec &X,int depth) {
        ++boxes;maxdep=max(depth,maxdep);
        Decision D{X};
        try {if(check(X,D))return true;}catch(Unresolved&){++failed;}
        int axis=-1;
        double widest=0;
        double scale[N]={.12,max(.15,X[1].val()),C.mode?1.:.65,1.,.6};
        for(int i=0;i<N;++i){
            if(X[i].hi-X[i].lo<2)continue;
            double w=X[i].rad()/(double(ONE)*scale[i]);
            double y=w*(.15+D.weight[i]);
            if(y>widest)axis=i,widest=y;
        }
        if(axis<0||depth>125||boxes>cap){
            cout<<"unresolved chart "<<C.quadrant<<" mode "<<C.mode<<" depth "<<depth<<" boxes "<<boxes<<" score "<<D.best<<'\n';
            for(int i=0;i<N;++i)cout<<setprecision(10)<<X[i].val()<<"+-"<<double(X[i].rad())/ONE<<" ";
            cout<<"\n";return false;
        }
        I old=X[axis];
        X[axis]=old.left();if(!prove(X,depth+1))return false;
        X[axis]=old.right();if(!prove(X,depth+1))return false;
        X[axis]=old;return true;
    }
};
int main(int argc,char**argv){
    int job=argc>1?stoi(argv[1]):-1;
    long long cap=argc>2?stoll(argv[2]):2000000000;
    I smin=root((one-kap)*half),smax=kap/smin,emax=root(one-sqr(smin/smax));
    I s=I::span(smin.lo,smax.hi);
    I angle=hull(-rat(415,1000),rat(415,1000));
    I unitSeg=hull(I(0),one);
    I E=I::span(0,emax.hi),Z=I::span(0,(one+v/q).hi);
    I cut=rat(1,5);
    long long total=0;
    if(rho.lo<=0 || p.lo<=0 || q.lo<=0 || v.lo<=0 ||
       (one-k*q).lo<=0 || (p*smin-q).lo<=0 || smax.hi>=ONE ||
       kap.lo<=0 || K0.lo<=0 || (rat(415,1000)+one-root(two)).lo<=0 ||
       (v-rat(7984522,10000000)).lo<=0 || (rat(7984523,10000000)-v).lo<=0)
        throw std::logic_error("constant check");
    for(int id=0;id<16;++id) {
        if(job>=0&&job!=id)continue;
        int type=id/4;
        Chart c{id%4,type<2?type+1:0};
        Vec X={s,Z,E,unitSeg,angle};
        if(type<2)X[1]=I::span(0,cut.hi),X[2]=unitSeg;
        if(type==2)X[1]=I::span(0,cut.hi),X[2].lo=cut.lo;
        if(type==3)X[1].lo=cut.lo;
        auto start=chrono::steady_clock::now();
        Proof p(c,cap);
        bool ok=p.prove(X,0);
        total+=p.boxes;
        cout<<(ok?"PASS ":"FAIL ")<<id<<" boxes "<<p.boxes<<" jets "<<p.steps<<" balanced "<<p.regular<<" smooth "<<p.smooth<<" retry "<<p.failed<<" depth "<<p.maxdep<<" seconds "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;
        if(!ok)return 1;
    }
    if(!total)return 2;
    cout<<"checked "<<total<<" boxes"<<endl;
}
