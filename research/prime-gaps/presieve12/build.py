"""Produce the periodic plus on-demand Filter for the prime-chain scanner."""
from pathlib import Path
import argparse
HERE=Path(__file__).resolve().parent
def transform(source:str)->str:
    start=source.index('struct Wheel {')
    stop=source.index('static inline U nearest(',start)
    return source[:start]+(HERE/'lazy.inc').read_text()+source[stop:]
def transform_validation(source:str)->str:
    key='((filter.data[i/64]>>(i%64))&1)'
    if source.count(key)!=1:raise ValueError('Expected one reference sieve test')
    return source.replace(key,'('+key+' && !filter.divides(i))')
if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--root',type=Path,default=HERE.parent)
    cli.add_argument('-o',type=Path,required=True)
    cli.add_argument('--validation',type=Path)
    args=cli.parse_args()
    if args.validation:
        args.validation.write_text(transform_validation((args.root/'speed11/validate.cpp').read_text()))
    args.o.write_text(transform((args.root/'speed11/sparse.cpp').read_text()))
