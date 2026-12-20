"""Use a short backward mask first and the exact 16-bit divisibility filter second."""
from pathlib import Path
from runpy import run_path
here=Path(__file__).resolve().parent
def transform(s,cut=113):
    reference=run_path(str(here/'patch.py'))['transform'](s,cut)
    selected=reference[reference.index('    struct Slot '):reference.index('static inline U nearest(')]
    a=selected.index('    Filter(){')
    b=selected.index('    void prepare(')
    c=selected.index('    inline L mask(')
    mask=selected[:a].replace('    U start=0;','')
    make=selected[a+len('    Filter(){'):b].rstrip()[:-1]
    prep=selected[b:c].split('start=anchor;')[1].rstrip()[:-1].replace('anchor','first')
    code=selected[c:]
    # After a medium-prime strike, descend from the next odd number.
    code=code.replace('return next>old ? next : 0;', '''if(next<=old)return 0;
                if(!divides(unsigned((next-start)>>1)))return next;
                if(next<=old+2)return 0;
                pos=unsigned(next-start-2);
                continue;''')
    s=s[:s.index('struct Wheel {')]+s[s.index('struct Filter {'):]
    s=s[:s.index('    U latest(')]+code+s[s.index('static inline U nearest('):]
    s=s.replace('    std::vector<Wheel> small;',mask)
    s=s.replace('    std::array<L,words> data;','')
    s=s.replace('        std::vector<int> head;',make)
    s=s[:s.index('        small.emplace_back(')]+s[s.index('        for(int q=13;'):]
    s=s[:s.index('            if(p)(q<=COARSE_LIMIT?')]+'''            if(p&&q>COARSE_LIMIT)primes.push_back(q);
        }
'''+s[s.index('        groups.resize('):]
    s=s.replace('        for(auto &w:small)w.write(data.data(),words,start,&w==small.data());',prep)
    s=s.replace('filter.latest(head[j],limit[j])','filter.latest(head[j],limit[j],j)')
    return '#define COARSE_LIMIT '+str(cut)+'\n'+s
