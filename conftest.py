"""Lets the tests import from every topic's code/ folder."""

import sys
from pathlib import Path

for folder in sorted(Path(__file__).parent.glob("0*/**/code")):
    sys.path.insert(0, str(folder))
