#include<bits/stdc++.h>
using namespace std;
using T=__int128;
int main(){
 long long a,b,s,c;int n=71,I=0,m=0;
 while(cin>>a>>b>>s>>c){
  T A=a,B=b,S=s,C=c;
  vector<T>d(n*n),e(n*n);
  for(int r=0;r<500;r++){
   e=d;
   for(int j=0;j<n;j++){
    int h[80],k=0;
    for(int i=n-1;i>=0;i--){
     while(k>=2 && (d[h[k-1]*n+j]-d[h[k-2]*n+j])*(h[k-1]-i)>=(d[i*n+j]-d[h[k-1]*n+j])*(h[k-2]-h[k-1]))k--;
     h[k++]=i;
    }
    for(int l=0,z=0;l<n;l++){
     while(z+1<k && d[h[z]*n+j]+T(h[z])*l*100000000000000LL>=d[h[z+1]*n+j]+T(h[z+1])*l*100000000000000LL)z++;
     int i=h[z];
     e[j*n+l]=min(d[j*n+l],d[i*n+j]+(A*(l-1)+B*j+T(100000000000000LL)*i-S)*l-C);
    }
   }
   if(e==d){m=max(m,r);break;}
   d.swap(e);
  }
  T worst=0;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int l=0;l<n;l++)
    worst=min(worst,d[i*n+j]+(A*(l-1)+B*j+T(100000000000000LL)*i-S)*l-C-d[j*n+l]);
  cout<<(long long)worst<<"\n";
 }
}
