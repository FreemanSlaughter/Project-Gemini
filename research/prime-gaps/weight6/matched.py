"""Estimate the marginal value of ranking at the same number of selections."""
from argparse import ArgumentParser
from pathlib import Path
from evaluate import HERE, TEST, TEST_START, predictions


def compare(directory):
    print('row','control_cut','selected','different','threshold','count42',
          'rank42','count30','rank30','count24','rank24',sep='\t')
    for row in range(1,5):
        pool = predictions(directory,row,TEST_START,TEST,641,32)
        pool.sort(key=lambda r: (-r[2],r[0]))
        for cut in (635,638):
            counted = [r for r in pool if r[1]<=cut]
            ranked = pool[:len(counted)]
            scores = [sum(r[j] for r in attempts)
                      for j in (3,4,5) for attempts in (counted,ranked)]
            print(row,cut,len(counted),sum(r[1]>cut for r in ranked),
                  f'{ranked[-1][2]:.12g}',*(f'{x:.10g}' for x in scores),sep='\t')


if __name__=='__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=HERE.parent)
    compare(parser.parse_args().root.resolve()/'bigger5')
