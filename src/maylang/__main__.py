"""
MayLang - Entry point for running as a module

python -m maylang <file.my>
"""

import sys
from maylang.cli.main import main

if __name__ == "__main__":
    sys.exit(main())

import sys
from maylang.cli.main import cli

if __name__ == "__main__":
    sys.exit(cli())
