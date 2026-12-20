"""Build a staged 367# scanner with paired snapshots and optional decision traces."""
import argparse,subprocess,sys
from pathlib import Path
local=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=local.parent)
p.add_argument('--reference',action='store_true')
p.add_argument('--trace',action='store_true')
p.add_argument('--gmp',action='store_true')
p.add_argument('-o',type=Path,required=True)
args=p.parse_args()
args.self_test=False
root=args.root.resolve()
here=root/'compact9'
code=(here/'compile.py').read_text()
exec(compile(code[code.index('code=(root'):code.rindex("flags=['-DPROFILE331'")],'compact9/compile.py','exec'))

# Paired snapshots preserve coarse prefix slots removed in later stages.
if not args.reference:
    patch('if(!base&&!dump&&!cascade&&!slide)return 1;', 'if(!cascade)return 1;')
    stages=(root/'rank8/stages.hpp').read_text()
    stages=stages.replace('int count(const uint8_t* tmp) const {','int count(const uint8_t* tmp, uint16_t* strikes=nullptr) const {')
    stages=stages.replace('n+=__builtin_popcount(unsigned(alive[k]) & ~unsigned(_mm512_test_epi32_mask(hits,one)));',
        '''uint16_t mask=_mm512_test_epi32_mask(hits,one);
            if(strikes)strikes[k]=mask;
            n+=__builtin_popcount(unsigned(alive[k]) & ~unsigned(mask));''')
    patch('#include "stages.hpp"',stages)
    patch('vector<uint8_t> strikes,snapshots,tmp(deep.cells+3);','vector<uint8_t> tmp(deep.cells+3);')
    patch('long entered=0,', '''const int stride=(length+15)/16;
 vector<uint16_t> hits(stride),snapshots;
 snapshots.reserve(2*stride*4096);
 long entered=0,''')
    patch('int d=stages.count(tmp.data());','int d=stages.count(tmp.data(), hits.data());')
    patch('strikes.insert(strikes.end(),tmp.begin(),tmp.begin()+deep.cells);',
          '''snapshots.insert(snapshots.end(),stages.alive.begin(),stages.alive.end());
     snapshots.insert(snapshots.end(),hits.begin(),hits.end());''')
    a=src.index('   strikes.resize(')
    b=src.index('   deep.advance();',a)
    src=src[:a]+src[b:]
    a=src.index('   auto get=')
    b=src.index('   auto finish=',a)
    src=src[:a]+'''   auto get=[&](Work& w,int side,bool &struck)->int{
     int &c=w.cursor[side];
     const int end=side?length:mid;
     const auto *p=snapshots.data()+(&w-jobs.data())*2*stride;
     while(c<end){
        int j=c/16;
        unsigned m=unsigned(p[j])&(~0u<<(c%16));
        if(m){
           int bit=__builtin_ctz(m),id=16*j+bit;
           if(id>=end)break;
           struck=(p[j+stride]>>bit)&1;
           c=id+1;
           return xs[id];
        }
        c=(j+1)*16;
     }
     return -1;
   };
'''+src[b:]
    patch('int x=get(w,w.side);','bool struck=false; int x=get(w,w.side,struck);')
    patch('if(deep.hit(strikes.data()+size_t(r)*deep.cells,x)){','if(struck){')
    patch('jobs.clear();strikes.clear();','jobs.clear();snapshots.clear();')
if args.trace:
    patch('jobs.push_back(', '''cout<<"chosen "<<first+long(blk)*batch+i<<'\\n';
     jobs.push_back(''')
    patch('++skipped;++w.scanned;', '''cout<<"skip "<<first+w.row<<' '<<x<<'\\n';
           ++skipped;++w.scanned;''')
    patch('if(res&(1U<<i)){','''cout<<"screen "<<first+w.row<<' '<<X[i]<<' '<<((res>>i)&1)<<'\\n';
       if(res&(1U<<i)){''')
flags=['-DPROFILE331','-DPRIMORIAL_BOUND=367']
if args.gmp:flags.append('-DREFERENCE_GMP')
subprocess.run(['g++','-std=c++17','-O3','-march=native','-I',root/'highengine','-I',root/'window7','-I',root/'rank8',
                *flags,'-x','c++','-','-o',args.o,'-lgmpxx','-lgmp'],input=src,text=True,check=True)
