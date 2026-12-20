"""Deferred strong-prime confirmation, compatible with the speed11 chain scanner."""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
def transform(source):
    def patch(x,y):
        nonlocal source
        assert source.count(x)==1,x
        source=source.replace(x,y)
    patch('std::string decimal(U n){',(HERE/'paired.inc').read_text()+'\nstd::string decimal(U n){')
    patch('        while(true){\n            int active=0;', '''        bool strict=false;
        for(;;){
        bool valid=true;
        Confirm confirmation;
        while(true){
            int active=0;''')
    patch('                if(test(q)){','''                if(!strict)valid&=confirmation.add(q);
                if(!strict||test(q)){''')
    patch('        for(int j=0;j<8;j++){\n            for(L gap:steps[j]){','''        if(strict || (valid&&confirmation.complete()))break;
        // A base-2 liar escaped the initial screen. Discard this block and replay strictly.
        strict=true;
        for(int j=0;j<8;j++){
            steps[j].clear();head[j]=edge[j];limit[j]=head[j]+bound;
        }
        }
        for(int j=0;j<8;j++){
            for(L gap:steps[j]){''')
    return source

if __name__=='__main__':
    path=Path(sys.argv[1]) if len(sys.argv)>1 else HERE.parent/'speed11/sparse.cpp'
    print(transform(path.read_text()),end='')
