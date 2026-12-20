// Compare all strike bytes to modular division for five production-sized widths.
int main(){
    cout<<"wheel width samples cells checked marked\n";
    for(auto setup:vector<pair<int,int>>{{367,13800},{367,14400},{379,14400},{397,15000},{401,15200},{409,15200}}){
        auto [p,n]=setup;
        mpz_class A=1;
        for(int q=2;q<=p;q++){
            bool prime=true;
            for(int j=2;j*j<=q;j++)if(q%j==0)prime=false;
            if(prime)A*=q;
        }
        long total=0,hits=0,samples=0;
        for(int parity=0;parity<2;parity++){
            mpz_class B=A*123+parity;
            Deep deep(A,B,n,n/2,196607);
            Stages stage(deep,{});
            for(int block=0;block<3;block++,B+=batch*A,deep.advance()){
                for(int row:{0,1,15,16,999,1024,4137,8192,16221,16382,16383}){
                    mpz_class v=B+row*A+deep.left;
                    vector<uint8_t> actual(deep.cells+3,7),expected(deep.cells);
                    for(int step=1;step<=3;step++){
                        int a=stage.splits[step-1],b=stage.splits[step];
                        deep.mark(row,actual.data(),a,b);
                        for(int j=a;j<b;j++){
                            int q=deep.primes[j].q;
                            int r=(q-mpz_fdiv_ui(v.get_mpz_t(),q))%q;
                            if(r%2)r+=q;
                            if(r/2<deep.cells)expected[r/2]=1;
                        }
                        if(!equal(expected.begin(),expected.end(),actual.begin())||
                           !all_of(actual.end()-3,actual.end(),[](int k){return k==7;}))
                            throw runtime_error("incorrect multiple or guard");
                        hits+=accumulate(expected.begin(),expected.end(),0);
                        total+=deep.cells;
                    }
                    ++samples;
                }
            }
        }
        cout<<p<<' '<<n<<' '<<samples<<' '<<n/2<<' '<<total<<' '<<hits<<'\n';
    }
}
