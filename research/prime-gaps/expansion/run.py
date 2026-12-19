"""Run a shared search tool with this directory's settings and results."""
import importlib
import os
from pathlib import Path
import sys

import groups

TOOLS = ('scan','estimate','audit_runs','compare','aggregate','targets','prefixes')
if __name__ == '__main__':
    if len(sys.argv)<2 or sys.argv[1] not in TOOLS:
        sys.exit('Usage: run.py {' + '|'.join(TOOLS) + '} [options]')
    root = Path(os.environ.get('GAP_ROOT',Path(groups.__file__).resolve().parent.parent))
    sys.path.insert(0,str(root/'aim'))
    sys.path.append(str(root/'early359'))  # share the threshold audit
    importlib.import_module(sys.argv.pop(1)).main()
