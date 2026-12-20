// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
// For each fixed prefix rank all choices of the final residue.
#include <bits/stdc++.h>
using namespace std;
constexpr int H=7600;
int main(int argc,char** argv){
    if(argc!=2)return 2;
    const int wheel=stoi(argv[1]);
    if(wheel!=401 && wheel!=409)return 3;
    vector<int> primes;
    double L=log(7.*8192.+1),p=1,v=1;
    for(int q=2;q<=16384;q++){
        bool ok=true;
        for(int r:primes){if(r*r>q)break;if(q%r==0){ok=false;break;}}
        if(!ok)continue;
        primes.push_back(q);
        if(q<=409)L+=log(q);
        if(q<=wheel)p*=q/(q-1.);
        else v*=1.-1./q;
    }
    p/=L;
    int g=1+int(42.540184521013998*L),k=lround(56./v);
    vector<double> empty(2*g+2,1);
    for(int i=1;i<int(empty.size());i++)empty[i]=empty[i-1]*(1-p);
    cout<<setprecision(14);
    int i,q;
    while(cin>>i>>q){
        vector<char> ok(2*g,1);
        for(int r:primes){
            if(r>wheel)break;
            int b;if(!(cin>>b) || b<0 || b>=r)return 4;
            if(r!=q)for(int j=(b+g-H)%r;j<2*g;j+=r)ok[j]=0;
        }
        vector<int> left,right;
        for(int j=0;j<g;j++){
            if(ok[g-1-j])left.push_back(j+1);
            if(ok[g+j])right.push_back(j);
        }
        vector<int> x,y;
        for(int a=0;a<q;a++){
            x.clear();y.clear();
            int count=0;
            for(int d:left)if((H-d+q*100)%q!=a){x.push_back(d);count+=d<=H;}
            for(int d:right)if((H+d)%q!=a){y.push_back(d);count+=d<H;}
            if(x.size()<=size_t(k) || y.size()<=size_t(k))return 5;
            int r=y.size();
            double mass=empty[x.size()+k];
            for(int j=k;j<int(x.size());j++){
                while(r>k && y[r-1]+x[j]>=g)--r;
                mass+=p*empty[j+r];
            }
            cout<<i<<' '<<q<<' '<<a<<' '<<count<<' '<<mass<<'\n';
        }
    }
}
