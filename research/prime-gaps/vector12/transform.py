"""Substitute an optimized eight-modulus Fermat screen into speed11."""
from pathlib import Path
from sys import argv
HERE=Path(__file__).resolve().parent
def transform(src):
    start=src.index('static inline unsigned fermat(')
    end=src.index('std::string decimal(',start)
    old=src[start:end]
    return src[:start]+old.replace('unsigned fermat(', 'unsigned original_fermat(')+(HERE/'screen.inc').read_text()+src[end:]
if __name__=='__main__':
    print(transform(Path(argv[1]).read_text()),end='')
