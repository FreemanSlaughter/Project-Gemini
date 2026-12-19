"""Verify the certified prime pairs without external dependencies.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu
"""
from pathlib import Path
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parent
    for gap in (2818, 2894, 3844, 4266):
        folder = root / f'record-{gap}'
        result = subprocess.run([sys.executable, '-I', 'check.py'], cwd=folder,
                                check=True, capture_output=True, text=True)
        if result.stdout != (folder/'result.txt').read_text():
            raise ValueError(f'Unexpected output for gap {gap}')
        print(result.stdout)
    print('All four pairs and all 13,818 interior composites verified.')


if __name__ == '__main__':
    main()
