"""Generate the location-weighted variant of the four-stage search."""
from pathlib import Path
import sys
import subprocess
import tempfile
here=Path(__file__).resolve().parent
root=Path(sys.argv[1]).resolve()
src=(root/'rank8/compile.py').read_text()
# Insert these changes after all the original rank8 source transformations.
changes=[
    ('#include "stages.hpp"','#include "stages.hpp"\n#include "weighted.hpp"'),
    ('Stages stages(deep,base?vector<int>{}:xs);',
     'Weighted stages(deep,base?vector<int>{}:xs,N);\n int u,v,w;'),
    ('int a=stages.count(tmp.data());','int a=stages.count(tmp.data(),u);'),
    ('int b=stages.count(tmp.data());','int b=stages.count(tmp.data(),v);'),
    ('int d=stages.count(tmp.data());','int d=stages.count(tmp.data(),w);'),
    ('if(!dump&&a>c32)continue;', 'if(!dump&&!stages.pass(a,u,c32,G32))continue;'),
    ('if(!dump&&b>c65)continue;', 'if(!dump&&!stages.pass(b,v,c65,G65))continue;'),
    ('if(d>ceiling)continue;', 'if(!stages.pass(d,w,int(ceiling),G196))continue;'),
    ('<<result.second;', '<<result.second<<" "<<u<<" "<<v<<" "<<w;')
]
g=list(map(int,sys.argv[3:6]))
assert len(g)==3 and all(0<=x<=20 for x in g)
extra=['-I',str(here),'-I',str(root/'rank8')]+[f'-DG{bound}={x}' for bound,x in zip([32,65,196],g)]
insert=''.join(f'patch({x!r},{y!r})\n' for x,y in changes)
src=src.replace('flags=[',insert+f'flags={extra!r}+[')
with tempfile.TemporaryDirectory() as td:
    script=Path(td)/'compile.py'
    script.write_text(src)
    subprocess.run([sys.executable,'-B',script,'--root',root,'-o',sys.argv[2],*sys.argv[6:]],check=True)
