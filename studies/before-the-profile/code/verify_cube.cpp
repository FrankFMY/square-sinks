// Standalone extension of the v0.1 labelled census, compiled as a single unit.
// The imported file supplies the generator, face tests and record representation.
#define CENSUS_WITHOUT_MAIN
#include "audit_v01.cpp"
#undef CENSUS_WITHOUT_MAIN

struct Boundary {
    int pos, neg;
    U bit;
    U separator=0;
};
struct Bin {
    long long profiles=0, positive=0, negative=0, risk[3]{};
};
int main() {
    Cube c(4);
    vector<Record> a;
    auto codes=generate(4);
    a.reserve(codes.size());
    for(U t:codes) a.push_back(inspect(c,t));
    assert(a.size()==5541744);
    sort(a.begin(),a.end(),[](auto& x, auto& y){return x.squares<y.squares;});
    U star[16]{};
    for(int v=0;v<16;++v) {
        for(int i=0;i<4;++i) star[v]|=c.bit[v][i];
        assert(pc(star[v])==4);
    }
    map<array<int,2>,Bin> stats;
    int total=0,mixed=0,largest=0;
    for(size_t p=0,q;p<a.size();p=q){
        for(q=p+1;q<a.size()&&a[q].squares==a[p].squares;++q){}
        ++total;
        int n=int(q-p);
        assert(n<=5);
        auto at=[&](int i)->const Record& {return a[p+i];};
        auto good=[&](int i){return at(i).bad<3;};
        auto diff=[&](int i,int j){return at(i).code^at(j).code;};
        Boundary b[2]{};
        int count=0;
        for(int i=0;i<n;++i) for(int j=0;j<n;++j) {
            if(good(i)&&!good(j)&&pc(diff(i,j))==1) {
                assert(count<2);
                b[count++]={i,j,diff(i,j),0};
            }
        }
        int distance=count<2 ? -1 : pc(diff(b[0].pos,b[1].pos));
        Bin &bin=stats[{count,distance}];
        ++bin.profiles;
        if(count)++mixed;
        if(distance>0) for(int j=0;j<2;++j){
            int u=b[j].pos;
            U path=diff(u,b[1-j].pos);
            for(int t=0;t<n;++t) if(good(t)&&pc(diff(u,t))==1&&(path&diff(u,t))){
                assert(!b[j].separator);
                b[j].separator=diff(u,t);
            }
            assert(b[j].separator);
        }
        for(int i=0;i<n;++i){
            if(good(i))++bin.positive; else ++bin.negative;
            if(!count){
                assert(good(i)==good(0));
                ++bin.risk[0];
                continue;
            }
            int disagreements=0;
            for(int j=0;j<count;++j)disagreements+=bool(diff(i,b[j].pos)&b[j].bit);
            assert(disagreements==int(!good(i)));
            // A guess is encoded by twice the probability of answering negative.
            // Use only measured bits, the profile and a fair coin. Check that the
            // decision is constant within each actual observation cell.
            int units=0;
            for(U omitted:star){
                auto decide=[&](int root){
                    for(int j=0;j<count;++j)
                        if(diff(root,b[j].pos)&b[j].bit&~omitted)return 2;
                    if(count==1)return int((omitted&b[0].bit)!=0);
                    if(distance==0)return 2*int((omitted&b[0].bit)&&(omitted&b[1].bit));
                    for(auto &x:b) if((omitted&x.bit)&&!(omitted&x.separator)
                                         &&!(diff(root,x.pos)&x.separator))return 2;
                    return 0;
                };
                int d=decide(i);
                for(int j=0;j<i;++j) if(!(diff(i,j)&~omitted)) assert(decide(j)==d);
                units+=good(i)?d:2-d;
            }
            assert(units<=2); // 2 / (2 * 16) = 1/16
            largest=max(largest,units);
            ++bin.risk[units];
        }
    }
    assert(total==1594224&&mixed==425856&&largest==2);
    cout<<"boundaries,positive_endpoint_distance,profiles,positive_inputs,negative_inputs,error_0,error_1_over_32,error_1_over_16\n";
    for(auto &row:stats){
        auto &b=row.second;
        cout<<row.first[0]<<","<<row.first[1]<<","<<b.profiles<<","<<b.positive<<","<<b.negative
            <<","<<b.risk[0]<<","<<b.risk[1]<<","<<b.risk[2]<<"\n";
    }
}
