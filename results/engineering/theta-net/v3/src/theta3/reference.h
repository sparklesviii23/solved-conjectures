// (c) 2026 Vlad-Andrei Pomirleanu
// A second, slab-materialized formulation of Prep::geometry, with explicit rounding order.
#pragma once
#ifndef __METAL_VERSION__
using std::min;
using std::max;
using std::abs;
#endif
TH_FUNC Edge3 original3(int i,int t,TH_DEVICE const Germ* g,TH_DEVICE const Chart& m) {
    int n=m.n;
    bool ribbon=m.ribbon;
    int j=column3(i,t,g,m);
    const bool keep=j>=0 && i!=j;
    j=max(0,j);
    int gap=abs(i-j);
    int hops=gap;
    if(t<8)hops=g[i].d[t];
    else for(int q=0;q<8;q++)hops=min(hops,int(g[i].d[q])+int(g[j].d[q]));
    int kind=(g[i].flags>>(2*t))&3u;
    bool bond=gap==1,link=kind==1,bridge=kind>1;
    float dist=bridge?1.55f:(link?1.7f:float(hops));
    float prior,local;
    if(!ribbon) {
        bool same=g[i].run==g[j].run && g[i].state/255.f>.5f, near=same && gap<=4;
        if(bond) prior=1.5f;
        else if(bridge) prior=2.55f;
        else if(link) prior=3.f;
        else if(near) {
            float u=1.6f*TH_SIN(.872664626f*gap),v=.8647f*gap;
            prior=TH_SQRT(u*u+v*v);
        }
        else if(same) prior=.8f*gap+.58f;
        else prior=min(1.48f*TH_POW(dist,.681f),12.5f+.2f*TH_SQRT(dist));
        local=bond?1.f:(bridge?.72f:((link||near)?.24f:0.f));
    } else {
        float d=float(gap)-1.f;
        float arc=5.9f*gap/TH_SQRT(1.f+.092f*d+d*d/39.0625f);
        float blend=min(.72f,max(0.f,(gap-4.f)/13.f));
        prior=bond?5.9f:(link?15.15f:(bridge?6.6f:
            arc+blend*(8.55f*TH_SQRT(dist+1.f)-arc)));
        local=(bond||link)?1.f:(bridge?.8f:0.f);
    }
    Edge3 result={};
    result.prior=prior;result.local=local;
    TH_LOCAL float *v=result.f,*inj=result.f+24;
    if(keep) {
        float q=0.f;
        for(int c=0;c<3;c++){
            float r=g[i].x[c]-g[j].x[c]; q=TH_FMA(r,r,q);
        }
        float r=TH_SQRT(q);
        v[0]=1.f;v[1]=i<j?-1.f:1.f;v[2]=float(i-j)/n;
        v[3]=th_log1p(float(gap))*.2f;v[4]=1.f/(1.f+gap);
        v[5]=.25f*th_log1p(dist); v[6]=1.f/(1.f+dist);
        v[7]=TH_TANH(prior*.1f);v[8]=TH_TANH(r*.1f);
        v[9]=bond; v[10]=local;v[11]=link;v[12]=bridge;
        v[13]=g[i].parent==j || g[j].parent==i;v[14]=float(abs(g[i].parent-g[j].parent))/n;
        v[15]=gap<=4;v[16]=gap>=12;v[17]=TH_TANH(.25f*(r-prior));
    
        if(ribbon) {
            v[2]=TH_TANH(float(i-j)/6.f); v[3]=TH_TANH(float(gap)/12.f);
            v[5]=TH_TANH(dist/6.f);v[7]=1.f/(1.f+prior/5.9f);
            v[8]=TH_TANH((r-prior)/(prior+5.9f));
            v[13]=bridge;v[14]=link;
            v[17]=TH_TANH((r-prior)/(prior+1.f));
            v[18]=link;v[19]=g[i].state/255.f;v[20]=g[j].state/255.f;
            v[21]=bridge;v[22]=float(gap>=12);v[23]=1.f/(1.f+gap);
        }
        inj[0]=v[11];inj[1]=v[12];inj[2]=local;inj[3]=v[17];
    }
    return result;
}
