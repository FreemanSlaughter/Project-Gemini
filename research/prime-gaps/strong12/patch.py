"""Use subtractive squaring in single or paired strong-primality tests."""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent

def transform(source):
    name='static inline bool test(U n){'
    assert source.count(name)==1
    start=source.index(name)
    end=source.index('\n}',start)
    body=source[start:end]
    assert body.count('Mod m(n);')==1
    source=source[:start]+(HERE/'strong.inc').read_text()+body.replace('Mod m(n);','StrongMod m(n);')+source[end:]
    if 'Mod a(n),b(v),c(' in source:
        source=source.replace('Mod a(n),b(v),c(','StrongMod a(n),b(v),c(')
    return source

if __name__=='__main__':
    src=Path(sys.argv[1]) if len(sys.argv)>1 else HERE.parent/'speed11/sparse.cpp'
    print(transform(src.read_text()),end='')
