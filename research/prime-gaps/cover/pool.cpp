#include <algorithm>
#include <cmath>
#include <iostream>
#include <random>
#include <fstream>
#include <vector>
#include <numeric>
using namespace std;
int main(int argc,char**argv){
 if(argc<4){cerr<<"Usage: optimize N P restarts [seed] [d]\n";return 1;}
 int n=atoi(argv[1]),pm=atoi(argv[2]),runs=atoi(argv[3]),d=argc>5?atoi(argv[5]):30;
 mt19937 rng(argc>4?atoi(argv[4]):20261219);
 vector<int> p;
 for(int i=2;i<=pm;i++){bool ok=true;for(int q:p)if(i%q==0)ok=false;if(ok)p.push_back(i);}
 int k=p.size(),best=n;
 vector<int> b(k),r(k),idx(k);iota(idx.begin(),idx.end(),0);
 vector<short> c(n),h(pm+1);
 auto output=[&](int count){if(count<best){best=count;b=r;cout<<count;for(int x:r)cout<<' '<<x;cout<<endl;}};
 int initial=n;
 for(int trial=0;trial<runs;trial++){
   fill(c.begin(),c.end(),0);
   int center=n/2+int(rng()%(n/2))-n/4;
   for(int i=0;i<k;i++){
     int q=p[i];
     r[i]=(d%q==0 ? (center+1+rng()%(q-1))%q : center%q);
     if(trial%4==3&&trial>3)r[i]=b[i];
     for(int j=r[i];j<n;j+=q)c[j]++;
   }
   int score=count(c.begin(),c.end(),0);
   initial=min(initial,score);
   output(score);
   int ns=trial%3==0?65:14;
   for(int sweep=0;sweep<ns;sweep++){
     double t=sweep+4>=ns?0:1.15*(ns-4-sweep)/(ns-4);
     shuffle(idx.begin(),idx.end(),rng);
     for(int i:idx){
       int q=p[i],old=r[i];
       for(int j=old;j<n;j+=q)score+=(--c[j]==0);
       fill_n(h.begin(),q,short(0));
       for(int j=0;j<n;j+=q){
         int len=min(n-j,q);
         for(int a=0;a<len;a++)h[a]+=(c[j+a]==0);
       }
       int val=*max_element(h.begin(),h.begin()+q),a=0;
       if(t==0){
         if(h[old]==val)a=old;
         else {int cnt=0;for(int j=0;j<q;j++)if(h[j]==val && rng()%++cnt==0)a=j;}
       }else{
         double weights[64]={};
         for(int j=0;j<64;j++)weights[j]=exp(-j/t);
         double sum=0;
         for(int j=0;j<q;j++)sum+=weights[min(val-h[j],63)];
         double pick=(rng()+0.5)/(rng.max()+1.)*sum;
         while(a+1<q&&(pick-=weights[min(val-h[a],63)])>0)a++;
       }
       r[i]=a;score-=h[a];for(int j=a;j<n;j+=q)c[j]++;
       output(score);
     }
   }
   {cout<<score;for(int x:r)cout<<" "<<x;cout<<endl;}
   if(trial%10000==0)cerr<<trial<<" best initial "<<initial<<" final "<<best<<"\n";
 }
}
